"""The agents: five setups that solve the same task, and all their prompts.

single      one agent reads everything, again and again, until it has cost as much as the full team
overlap     two agents each read everything and send a free report to the chair, who compares
reports     four specialists read their own documents twice and send a free report to the chair, who compares
crosscheck  the specialists write facts on a shared sheet. Then each one gets the facts of the others and checks
            them against its own documents. The chair brings both together.
committee   crosscheck, and then a challenger tries to disprove every finding
"""
import json
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict, dataclass, field
from threading import Lock

from .finance import INVEST_FROM, RENEGOTIATE_FROM, SELLER, annual_return, correct, price_cut

RULE = """A contradiction means: passages from two or more documents cannot all be true, or together they show that the \
project cannot be built or run as the seller's financial model assumes. Consider the whole data room. Do not report \
missing information, general risks, or differences that disappear once you understand all passages correctly. Give every \
passage that is needed to show the contradiction. Copy quotes word for word, one or two sentences each."""

CHAIR = f"You chair an investment committee for battery storage projects.\n{RULE}"
REPORT_TASK = ("Write a report for the chair with everything in your documents that matters for the investment, including "
               "possible contradictions with other documents. Quote the sentences you rely on word for word, with the "
               f"name of the document.\n{RULE}")

# Who reads what. The two sides of every planted contradiction lie with different specialists, so a team cannot find
# them without a handover.
SPECIALISTS = {
    "the financial model": [
        "financial_model", "seller_profile", "company_register_extract", "tax_note", "minutes_seller",
        "development_receipts", "management_contract"],
    "grid and revenue": [
        "grid_contract", "revenue_contract", "grid_technical_rules", "grid_study", "metering_concept",
        "protection_settings", "substation_minutes", "grid_letters", "market_report", "optimiser_profile",
        "it_interface", "trading_examples", "customer_survey"],
    "supply and construction": [
        "supply_contract", "site_plan", "acoustic_data_sheet", "engineering_schedule", "inverter_data_sheet",
        "fire_protection_concept", "container_data_sheet", "foundation_design", "species_report",
        "drainage_concept", "permit_letters", "factory_visit", "spare_parts_list", "construction_safety"],
    "risk and insurance": [
        "warranty", "insurance_offer", "land_lease", "warranty_counting_rules", "warranty_care_plan",
        "road_and_bridge_survey", "neighbour_agreements", "insurance_general_terms", "insurer_visit_notes",
        "land_register_extract", "flood_and_hail_report", "land_handover", "supplier_claims_history",
        "cell_test_report"],
}
MOST_PASSES = 12        # of the single agent


# ---------- what the agents must return ----------

def _object(**properties):
    return {"type": "object", "properties": properties, "required": list(properties), "additionalProperties": False}


def _list(item):
    return {"type": "array", "items": item}


TEXT = {"type": "string"}
REPORT = _object(report=TEXT)
VERDICTS = _object(verdicts=_list(_object(number={"type": "integer"}, keep={"type": "boolean"}, reason=TEXT)))
CORRECTIONS = _object(corrections=_list(_object(
    input={"type": "string", "enum": list(asdict(SELLER))}, value={"type": "number"}, reason=TEXT)))
DECISION = _object(decision={"type": "string", "enum": ["invest", "renegotiate", "reject"]}, reason=TEXT)


def facts_of(room) -> dict:
    document = {"type": "string", "enum": list(room.documents)}
    return _object(facts=_list(_object(document=document, fact=TEXT, value=TEXT, quote=TEXT)))


def findings_of(room) -> dict:
    document = {"type": "string", "enum": list(room.documents)}
    return _object(findings=_list(_object(title=TEXT, passages=_list(_object(document=document, quote=TEXT)), why=TEXT)))


# ---------- shared parts ----------

@dataclass
class Result:
    setup: str
    findings: list
    cost: float = 0.0                             # in dollars at list price, including the final decision
    search_cost: float = 0.0                      # cost until the list of findings was ready
    corrections: dict = field(default_factory=dict)
    annual_return: float = 0.0
    price_cut: float = 0.0                        # euros less that bring the return back to the target
    decision: str = ""
    reason: str = ""
    dropped: list = field(default_factory=list)   # findings that the challenger removed
    handed_over: str = ""                         # everything that the chair got from the others
    opened: list = field(default_factory=list)    # files that at least one agent opened


class Work:
    """Gives the agents of one setup their files, and adds up what they cost and open."""
    def __init__(self, room, llm, before=None):
        self.room, self.llm, self.lock = room, llm, Lock()
        self.cost, self.opened = (before.cost, set(before.opened)) if before else (0.0, set())

    def ask(self, role: str, system: str, prompt: str, schema: dict, folder=None) -> dict:
        answer, cost, opened = self.llm.ask(role, system, prompt, schema, folder)
        with self.lock:
            self.cost += cost
            self.opened |= opened
        return answer

    def read(self, role: str, system: str, names: list, task: str, schema: dict, opened: set) -> dict:
        """A task about documents. The agent gets a folder with these files, which it opens and searches itself."""
        names = sorted(names)
        files = "Your documents are in the current folder. Open and search them: " + ", ".join(f"{n}.md" for n in names) + "."
        rest = [f"{name}.md" for name in names if name not in opened]
        if opened and rest:
            files += "\nNobody has opened these files yet: " + ", ".join(rest) + "."
        return self.ask(role, system, f"{files}\n\n{task}", schema, self.room.folder_with(names))

    def result(self, setup: str, findings: list, **more) -> Result:
        return Result(setup, findings, self.cost, opened=sorted(self.opened & set(self.room.documents)), **more)


def _specialists(work: Work, step: str, task, schema: dict) -> dict:
    """Asks all specialists at the same time. Each one gets only its own files. Returns area -> answer."""
    opened = set(work.opened)

    def ask(area):
        system = (f"You are the specialist for {area} in an investment committee for battery storage projects. "
                  "Your colleagues read the other documents.")
        return work.read(f"specialist, {step}: {area}", system, SPECIALISTS[area], task(area), schema, opened)

    with ThreadPoolExecutor(len(SPECIALISTS)) as pool:
        return dict(zip(SPECIALISTS, pool.map(ask, SPECIALISTS)))


def _compare_reports(setup: str, texts: dict, work: Work) -> Result:
    """The chair sees only the reports, not the documents."""
    handed_over = "\n\n".join(f"Report, {author}:\n{text}" for author, text in texts.items())
    findings = work.ask("chair: compare reports", CHAIR, f"{handed_over}\n\nFind every contradiction between the "
                        "documents.", findings_of(work.room))["findings"]
    return _conclude(work, work.result(setup, findings, handed_over=handed_over))


def _conclude(work: Work, result: Result) -> Result:
    """The same last step for every setup: findings -> corrected inputs -> return (code) -> decision."""
    work = Work(work.room, work.llm)
    result.search_cost = result.cost
    if result.findings:
        answer = work.ask("chair: correct the model",
            "You correct the inputs of a financial model. You never calculate the return yourself.",
            "The seller's inputs (shares between 0 and 1, amounts in euros, limited_hours = hours a year in which only "
            "half the power may be used, delay_months = months after the planned start, years = years of operation):\n"
            + _json(asdict(SELLER)) + "\n\nConfirmed contradictions:\n" + _json(result.findings) +
            "\n\nWhich inputs are wrong, and what is the right value? The binding contract counts, not the seller's model.",
            CORRECTIONS)
        result.corrections = {c["input"]: c["value"] for c in answer["corrections"]}
    inputs = correct(result.corrections)
    result.annual_return, result.price_cut = annual_return(inputs), price_cut(inputs)
    answer = work.ask("chair: decide",
        "You chair an investment committee for battery storage projects. Policy of the fund: invest from "
        f"{INVEST_FROM:.0f}% return, renegotiate from {RENEGOTIATE_FROM:.0f}%, otherwise reject.",
        f"Return in the seller's model: {annual_return():.1f}%. Return after the corrections: "
        f"{result.annual_return:.1f}%.\n\nContradictions:\n{_json(result.findings)}\n\nDecide, and give the "
        "reason in two sentences for the investor.", DECISION)
    result.cost += work.cost
    result.decision, result.reason = answer["decision"], answer["reason"]
    return result


def _json(value) -> str:
    return json.dumps(value, ensure_ascii=False, indent=1)


# ---------- the five setups ----------

def single(room, llm, budget: float = 0) -> Result:
    """Pass 1 finds, every later pass reads everything again and improves the list, until the agent has cost as much as
    the budget. It stops early when two passes in a row change nothing."""
    system = f"You check the data room of a battery storage project for an investor.\n{RULE}"
    work, findings, last, history = Work(room, llm), [], 0, []
    while not history or (work.cost + last <= budget and len(history) < MOST_PASSES
                          and not (len(history) > 2 and history[-1] == history[-2] == history[-3])):
        task = "Find every contradiction between the documents."
        if history:
            task = ("Your list so far:\n" + _json(findings) + "\n\nRead the documents again. Add what you "
                    "missed, remove what is wrong, and return the complete list.")
        spent = work.cost
        findings = work.read("single agent", system, list(room.documents), task, findings_of(room),
                             set(work.opened))["findings"]
        last = work.cost - spent
        history.append(sorted(sorted((p["document"], p["quote"]) for p in f["passages"]) for f in findings))
    return _conclude(work, work.result("single", findings))


def overlap(room, llm) -> Result:
    """Every document is read twice, as in the other teams, but nobody sees only one side of a contradiction. The
    difference to `reports` is the cost of splitting the documents."""
    work = Work(room, llm)

    def ask(name):
        system = "You are one of two reviewers in an investment committee for battery storage projects. You both read everything."
        return work.read(f"{name}, report", system, list(room.documents), REPORT_TASK, REPORT, set())["report"]

    names = ["reviewer 1", "reviewer 2"]
    with ThreadPoolExecutor(2) as pool:
        return _compare_reports("overlap", dict(zip(names, pool.map(ask, names))), work)


def reports(room, llm) -> Result:
    """The usual team. The specialists read twice, as in the cross-check, but the second time they know only their own
    report. So the comparison does not reward the cross-check for extra reading."""
    work = Work(room, llm)
    first = _specialists(work, "report", lambda area: REPORT_TASK, REPORT)
    second = _specialists(work, "report, second reading", lambda area: (
        f"{REPORT_TASK}\n\nThis is your first version:\n{first[area]['report']}\n\nRead your documents again and return "
        "the complete report, with everything that is missing or wrong in the first version."), REPORT)
    return _compare_reports("reports", {area: a["report"] for area, a in second.items()}, work)


def crosscheck_and_committee(room, llm) -> tuple:
    """Returns two results, without and with the challenger. They share the first steps."""
    # 1. Every specialist writes the facts of its own documents on the shared sheet.
    work = Work(room, llm)
    task = ("Write down every fact in these documents that another document could also state or depend on. Give the "
            "value with its unit and all conditions. If a value must be calculated, calculate it and say how. "
            "Copy the quote word for word.")
    sheet = {area: a["facts"] for area, a in _specialists(work, "facts", lambda area: task, facts_of(room)).items()}

    # 2. Every specialist goes back to its own documents with the facts of the others.
    def cross_check(area):
        others = [fact for other, found in sheet.items() if other != area for fact in found]
        return ("Your colleagues found these facts in documents that you have not read:\n" + _json(others) +
                f"\n\n{RULE}\nGo through your documents again. Which passages contradict a fact of your colleagues? "
                "Also report contradictions between your own documents.")
    checks = _specialists(work, "cross-check", cross_check, findings_of(room))
    raised = [finding for answer in checks.values() for finding in answer["findings"]]

    # 3. The chair brings the sheet and the cross-checks together.
    handed_over = _json([fact for found in sheet.values() for fact in found]) + "\n" + _json(raised)
    findings = work.ask("chair: compare", CHAIR, "Shared fact sheet and contradictions raised by your specialists:\n"
                        + handed_over + "\n\nReturn the complete list of contradictions between the documents, each "
                        "one only once. Add those that nobody has raised.", findings_of(room))["findings"]
    before = work.result("crosscheck", findings, handed_over=handed_over)

    # 4. The challenger tries to disprove them. It can open and search all documents.
    more, dropped = Work(room, llm, before=work), []
    if findings:
        system = (f"You are the challenger in an investment committee for battery storage projects.\n{RULE}\n"
                  "Try to prove each finding wrong. Search the documents in the current folder: read the passages in "
                  "context and look for anything that explains the difference. Keep a finding if you cannot disprove it.")
        numbered = [{"number": i, **finding} for i, finding in enumerate(findings, 1)]
        answer = more.ask("challenger", system, "Files: " + ", ".join(f"{d}.md" for d in room.documents) +
                          "\n\nFindings:\n" + _json(numbered) + "\n\nGive a verdict for every finding.",
                          VERDICTS, room.folder_with(list(room.documents)))
        why = {v["number"]: v["reason"] for v in answer["verdicts"] if not v["keep"]}
        dropped = [{**f, "reason": why[i]} for i, f in enumerate(findings, 1) if i in why]
        findings = [f for i, f in enumerate(findings, 1) if i not in why]
    after = more.result("committee", findings, handed_over=handed_over, dropped=dropped)
    return _conclude(work, before), _conclude(more, after)
