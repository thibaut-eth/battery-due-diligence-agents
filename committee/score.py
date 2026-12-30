"""Compares findings with the known truth. No model involved.

A finding counts if its quotes really are in the named documents and cover the planted sentence. The other quote must come
from a document that still states the old value. For a hard contradiction, it must cover the second sentence that is
needed. With only one of the two, the finding is incomplete: not found, but no false alarm. Everything else is one.
"""
import re


def plain(text: str) -> str:
    """Text without formatting, so that a quote matches even with other spaces, quotes or table lines."""
    text = re.sub("[’‘“”\"]", "'", text).replace("–", "-").replace("\u00a0", " ")
    return re.sub(r"[\s|*#]+", " ", text).strip().lower()


def locate(quote: str, text: str):
    """Position (start, end) of a quote in the plain text. For `a ... b`, the longest piece counts."""
    pieces = sorted((plain(p).strip(" .\"'") for p in re.split(r"\.\.\.|…", quote)), key=len, reverse=True)
    if not pieces or len(pieces[0]) < 8:
        return None
    start = plain(text).find(pieces[0])
    return None if start < 0 else (start, start + len(pieces[0]))


def covers(quote: str, sentence: str, text: str) -> bool:
    """Whether a quote and a planted sentence overlap in the document."""
    spot, target = locate(quote, text), locate(sentence, text)
    return bool(spot and target and spot[0] < target[1] and target[0] < spot[1])


def match(item: dict, sides: list, room) -> str:
    """Whether the quotes show a contradiction or trap: "complete", "incomplete" or ""."""
    planted = [i for i, (doc, quote) in enumerate(sides) if doc == item["document"]
               and any(covers(quote, sentence, room.documents[doc]) for sentence in item["sentences"])]
    if needed := item.get("needs"):
        linked = any(doc == needed["document"] and covers(quote, needed["sentence"], room.documents[doc]) for doc, quote in sides)
        return "complete" if planted and linked else "incomplete" if planted or linked else ""
    against = item.get("against", room.documents)
    return "complete" if any(doc in against for k in planted for i, (doc, _) in enumerate(sides) if i != k) else ""


def labels(finding: dict, room) -> list:
    """What a finding is about: ids of contradictions, "H1 incomplete", a trap such as "T1", or "false alarm"."""
    sides = [(p["document"], p["quote"]) for p in finding["passages"]
             if p["document"] in room.documents and locate(p["quote"], room.documents[p["document"]])]
    if len(sides) < 2:
        return ["false alarm"]
    found = {i: match(item, sides, room) for i, item in room.planted.items()}
    complete = [i for i, how in found.items() if how == "complete"]
    half = [f"{i} incomplete" for i, how in found.items() if how == "incomplete"]
    traps = [i for i, trap in room.traps.items() if match(trap, sides, room) == "complete"]
    return complete + half if complete else traps[:1] or half or ["false alarm"]


def written_down(text: str, sentence: str) -> bool:
    """Whether at least 25 characters in a row, or a whole shorter sentence, were copied."""
    a, b = plain(text), plain(sentence)
    return any(b[i:i + 25] in a for i in range(max(1, len(b) - 24)))


def score(result, room) -> dict:
    about = [labels(finding, room) for finding in result.findings]
    found = [i for i in room.planted if any(i in each for each in about)]
    lost = {}
    for i in room.planted.keys() - set(found):      # the core of the research question: where did it get lost?
        item = room.planted[i]
        needed = [item["sentences"][0]] + ([item["needs"]["sentence"]] if "needs" in item else [])
        if any(i in labels(finding, room) for finding in result.dropped):
            lost[i] = "dropped by the challenger"
        elif not result.handed_over:
            lost[i] = "not noticed"
        elif all(written_down(result.handed_over, sentence) for sentence in needed):
            lost[i] = "the chair had both facts, but did not connect them"
        else:
            lost[i] = "not handed over"
    return {
        "setup": result.setup, "found": len(found), "planted": len(room.planted), "lost": dict(sorted(lost.items())),
        "false_alarms": sum(each == ["false alarm"] or each[0] in room.traps for each in about), "labels": about,
        "return": round(result.annual_return, 1), "decision": result.decision,
        "decision_right": result.decision == room.true_decision, "cost": result.cost,
    }
