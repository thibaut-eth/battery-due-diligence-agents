"""A data room: the documents that the agents may read, and the truth that they never see."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from .agents import SPECIALISTS
from .finance import annual_return, correct, right_decision

ROOT = Path(__file__).resolve().parent.parent
CONTRACTS = ["financial_model", "grid_contract", "supply_contract", "warranty", "insurance_offer", "site_plan",
             "land_lease", "revenue_contract"]


class Room:
    def __init__(self, name: str):
        truth = json.loads((ROOT / "truth.json").read_text(encoding="utf-8"))
        self.name, self.title = name, truth["rooms"][name]["title"]
        self.planted = {i: truth["contradictions"][i] for i in truth["rooms"][name]["contradictions"]}
        self.traps = truth["traps"]
        others = [doc for names in SPECIALISTS.values() for doc in names if doc not in CONTRACTS]
        self.documents = {doc: (ROOT / "data_rooms" / name / f"{doc}.md").read_text(encoding="utf-8")
                          for doc in CONTRACTS + others}
        self.true_return = annual_return(correct({c["model_input"]: c["true_value"] for c in self.planted.values()}))
        self.true_decision = right_decision(self.true_return)
        self._copies = TemporaryDirectory()

    def folder_with(self, names: list) -> Path:
        """A copy of these files, so that an agent can open neither a colleague's files nor the truth."""
        folder = Path(self._copies.name) / ("all" if len(names) == len(self.documents) else names[0])
        folder.mkdir(exist_ok=True)
        for name in names:
            (folder / f"{name}.md").write_text(self.documents[name], encoding="utf-8")
        return folder
