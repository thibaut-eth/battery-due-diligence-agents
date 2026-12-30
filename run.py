"""Runs the setups on one data room, prints the comparison and writes it to outputs/.

python3 run.py room_2 --replay      with the recorded answers, free
python3 run.py room_2               with real agents, uses your Claude plan (about 20 minutes)
"""
import argparse
import json
from concurrent.futures import ThreadPoolExecutor

from committee.agents import crosscheck_and_committee, overlap, reports, single
from committee.checklist import checklist
from committee.llm import ClaudeCode, ModelError, Replay
from committee.room import ROOT, Room
from committee.score import score

OUTPUTS = ROOT / "outputs"
NAMES = {
    "checklist": "Checklist without AI",
    "single": "One agent",
    "overlap": "Two agents, both read everything",
    "reports": "Four specialists, free reports",
    "crosscheck": "Four specialists, fact sheet and cross-check",
    "committee": "The same with a challenger",
}


def run(room, llm) -> list:
    if room.name == "room_1":       # the simple contradictions, only as a first check of one agent
        return [checklist(room), single(room, llm)]
    with ThreadPoolExecutor(3) as pool:
        two, free, both = (pool.submit(setup, room, llm) for setup in (overlap, reports, crosscheck_and_committee))
        two, free, (sheet, full) = two.result(), free.result(), both.result()
    return [checklist(room), single(room, llm, budget=full.search_cost), two, free, sheet, full]    # equal budget


def table(scores: list) -> str:
    lines = ["| Setup | Found | False alarms | Return | Decision | Cost (API list price) |", "|---|---|---|---|---|---|"]
    lines += [f"| {NAMES[s['setup']]} | {s['found']} of {s['planted']} | {s['false_alarms']} | {s['return']}% | "
              f"{s['decision']}{'' if s['decision_right'] else ' (wrong)'} | ${s['cost']:.2f} |" for s in scores]
    return "\n".join(lines)


def report(room, results: list, scores: list) -> str:
    """The result of one room as a page to read."""
    parts = [f"# {room.name.replace('_', ' ').capitalize()}: {room.title}",
             f"True return {room.true_return:.1f}%, right decision: {room.true_decision}.", table(scores)]
    for result, s in zip(results, scores):
        parts.append(f"## {NAMES[result.setup]}")
        for finding, about in zip(result.findings, s["labels"]):
            hits = [room.planted[i]["title"] for i in about if i in room.planted]
            mark = "✓ " + "; ".join(hits) if hits else "◐ Incomplete" if "incomplete" in about[0] else "✗ False alarm"
            quotes = "\n".join(f"- `{p['document']}`: {' '.join(p['quote'].split())}" for p in finding["passages"])
            parts.append(f"**{mark}.** {finding['title']}\n{quotes}")
        parts += [f"**– Missed:** {room.planted[i]['title']} ({why})." for i, why in s["lost"].items()]
        if not result.findings:
            parts.append("No contradictions reported.")
        if result.reason:
            parts.append(f"**Decision: {result.decision}.** {result.reason}")
    return "\n\n".join(parts) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("room", choices=["room_1", "room_2", "room_3", "room_4"])
    parser.add_argument("--replay", action="store_true", help="use the recorded answers")
    options = parser.parse_args()

    room, answers = Room(options.room), OUTPUTS / "answers" / f"{options.room}.jsonl"
    llm = Replay(answers) if options.replay else ClaudeCode()
    try:
        results = run(room, llm)
    except ModelError as error:
        raise SystemExit(f"Stopped: {error}")
    scores = [score(result, room) for result in results]
    print(table(scores))
    (OUTPUTS / f"{room.name}.md").write_text(report(room, results, scores), encoding="utf-8")
    if not options.replay:
        answers.write_text("".join(json.dumps(call, ensure_ascii=False) + "\n" for call in llm.log), encoding="utf-8")


if __name__ == "__main__":
    main()
