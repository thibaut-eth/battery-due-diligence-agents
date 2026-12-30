# Who Finds the Flaw That Kills the Deal? – Proof of Concept

**Can AI agents find contradictions that are spread over many documents?** This repository is a small proof of concept for a master's thesis proposal at the ETH Zurich Agentic Systems Lab. A team of agents checks the documents of a battery storage project, corrects the seller's financial model and recommends to invest, renegotiate or reject. The same task is given to a single agent, so that the comparison shows whether a team is worth it.

## The problem

Developers often sell battery projects shortly before construction. The buyer gets a data room full of contracts, reports and data sheets, and different experts check different parts. Some flaws show only when two or three documents are read together. For example, a loaded lorry weighs 40 tonnes, but the bridge on the way to the site carries only 30.

## Flow

```
data_rooms/      →   run.py + committee/   →   outputs/
(48 documents)       (agents and scoring)      (findings and decision)
                              ↑
                         truth.json
                 (only for scoring, no agent sees it)
```

```
data_rooms/
  room_1 ... room_4      # Four versions of the same fictional project, 48 files each
truth.json               # The planted contradictions and traps
run.py                   # Runs all setups on one room
committee/
  agents.py              # The five agent setups with all prompts
  finance.py             # The financial model: code calculates the return, not an agent
  checklist.py           # A fixed checklist without AI, for comparison
  score.py               # Compares the findings with the truth
  llm.py, room.py        # Connection to the model, access to the documents
outputs/
  room_1.md ...          # Findings, false alarms and decision of every setup
  answers/               # All recorded prompts and answers
```

## What the team does

| Step | Agent | Input | Output |
|---|---|---|---|
| 1 | Four specialists: financial model, grid, supply, risk | Only their own documents | Shared fact sheet, each fact with an exact quote |
| 2 | The same specialists, cross-check | Own documents + facts of the others | Possible contradictions |
| 3 | Chair | Fact sheet + possible contradictions | One list of contradictions |
| 4 | Challenger | The list + all documents | The list without the findings that it could disprove |
| 5 | Chair | The list + inputs of the model | Corrected inputs and a decision, code calculates the return |

This team is compared with a checklist without AI, a single agent, two agents that both read everything, and the usual team, in which specialists send free reports to the chair. All agents use the same model (Claude Haiku 5.5). The single agent may reread everything until it has cost as much as the full team.

## The fictional project

**Battery Park Weidenfeld** is an invented project with 20 MW and 40 MWh. The seller promises a yearly return of 11.2%. The data room has 48 text files with about 200,000 words. The agents open and search the files themselves.

## The planted contradictions (ground truth)

Room 1 holds twelve simple contradictions between two documents, all listed in `truth.json`. Rooms 2 and 3 hold four hard ones each. For these, an agent must combine three documents. Room 4 holds none. Every room also has four traps that look like an error but are none.

| Room | Planted contradiction | Where it shows up |
|---|---|---|
| 2 | **Late approval:** the wiring plans come too late for the ten-month check of the grid operator | `engineering_schedule`, `grid_contract` |
| 2 | **Weak bridge:** the lorries weigh 40 tonnes, the bridge carries 30 | `road_and_bridge_survey`, `supply_contract` |
| 2 | **Slow fire brigade:** it needs 20 minutes, the insurance premium assumes 15 | `fire_protection_concept`, `insurance_offer` |
| 2 | **Unpaid visits:** the warranty needs four visits a year, the price includes two | `warranty_care_plan`, `supply_contract` |
| 3 | **Noise at night:** the plant is louder than the lease allows | `acoustic_data_sheet`, `land_lease` |
| 3 | **Shared cable:** wind turbines next door have priority on the same line | `neighbour_agreements`, `site_plan` |
| 3 | **Slow reaction:** the plant is too slow for the service on which the low fee is based | `inverter_data_sheet`, `revenue_contract` |
| 3 | **Used-up warranty:** free network support counts towards the warranty limit | `warranty_counting_rules`, `grid_contract` |

The third document is always the seller's `financial_model`.

## Results

In room 1, the single agent found all twelve contradictions without a false alarm. Rooms 2 to 4 together:

| Setup | Found | False alarms | Right decisions | Cost (API list price) |
|---|---|---|---|---|
| Checklist without AI | 0 of 8 | 3 | 1 of 3 | $0.00 |
| **One agent** | **8 of 8** | **0** | **3 of 3** | **$3.88** |
| Two agents, both read everything | 7 of 8 | 10 | 3 of 3 | $4.59 |
| Four specialists, free reports | 6 of 8 | 12 | 2 of 3 | $6.69 |
| Four specialists, fact sheet and cross-check | 8 of 8 | 9 | 2 of 3 | $4.65 |
| The same with a challenger | 7 of 8 | 5 | 3 of 3 | $4.88 |

- **One agent was enough.** On clean text of this size, no team was better.
- **The cross-check beat free reports.** With free reports, the chair had both facts of each lost contradiction in front of it, but did not connect them. In the cross-check, every specialist compares.
- **The challenger helps and hurts.** It removed four false alarms, but also one real contradiction (slow reaction, room 3).

## Limitations

This is a first hint, not an evaluation.

- Each setup ran once per room. Three repeats were planned, but skipped after the results were known.
- I designed the errors as well as the agents. Earlier versions of the test were easier, and every team found almost everything.
- Room 2 ran twice. After the first run, I corrected one table in the documents and one detail of the scoring. In that first run, free reports found 1 of 4 and the cross-check 4 of 4. Room 1 ran before this correction.
- About nine of the 36 false alarms from the AI setups have a point, because some harmless files do not fit together perfectly.
- The contradiction that the challenger removed is debatable. The plant needs five seconds for its full power, but no document says how much of it must be offered as fast reserve.

The thesis would add repeated runs, larger rooms, Excel files and scans, smaller and larger models, real contracts, and errors hidden by practitioners.

## How to run

Python 3.9 or later, nothing to install.

```bash
python3 run.py room_2 --replay    # repeats the scoring with the recorded answers, free
python3 run.py room_2             # new run, needs Claude Code and uses your Claude plan
```

## Author

Thibaut Glemet – MSc Management, Technology and Economics, ETH Zurich. The code was written with the help of Claude Code.
