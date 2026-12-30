"""The connection to the model. Both classes have the same `ask` method, which returns (answer, cost in dollars, files opened).

ClaudeCode  runs Claude Code in the background (`claude -p`). It uses your Claude plan, so no API key is needed.
Replay      returns the recorded answers of an earlier run. Free, and it needs no account.
"""
import json
import subprocess
import tempfile
import threading
import time
from pathlib import Path

MODEL = "claude-haiku-5-5"    # one model for all setups, otherwise the comparison is unfair
EFFORT = "medium"
TIMEOUT = 1800                # seconds per call


class ModelError(RuntimeError):
    pass


class ClaudeCode:
    def __init__(self):
        self.log, self._lock = [], threading.Lock()

    def ask(self, role: str, system: str, prompt: str, schema: dict, folder: Path = None) -> tuple:
        """The answer fits the schema. With a folder, the agent may read and search the files in it, and nothing else.
        A call that fails is repeated once."""
        try:
            return self._ask(role, system, prompt, schema, folder)
        except ModelError:
            return self._ask(role, system, prompt, schema, folder)

    def _ask(self, role, system, prompt, schema, folder) -> tuple:
        command = ["claude", "-p", "--model", MODEL, "--effort", EFFORT, "--output-format", "stream-json", "--verbose",
                   "--json-schema", json.dumps(schema), "--system-prompt", system, "--tools", "Read,Grep" if folder else "",
                   "--restricted", "--safe-mode", "--strict-mcp-config", "--no-session-persistence"]
        started = time.time()
        with tempfile.TemporaryDirectory() as empty:
            try:
                done = subprocess.run(command, input=prompt, capture_output=True, text=True, encoding="utf-8",
                                      timeout=TIMEOUT, cwd=folder or empty)
            except FileNotFoundError:
                raise ModelError("The command `claude` was not found. Install Claude Code, see README.") from None
            except subprocess.TimeoutExpired:
                raise ModelError(f"{role}: no answer after {TIMEOUT} seconds.") from None
        try:
            events = [json.loads(line) for line in done.stdout.splitlines() if line.strip()]
            reply = next(event for event in events if event.get("type") == "result")
        except (json.JSONDecodeError, StopIteration):
            raise ModelError(f"{role}: {(done.stderr or done.stdout).strip()[:500]}") from None
        if reply.get("is_error") or "structured_output" not in reply:
            raise ModelError(f"{role}: {str(reply.get('result') or reply.get('subtype'))[:500]}")
        answer, cost, opened = reply["structured_output"], reply.get("total_cost_usd", 0.0), files_opened(events)
        with self._lock:
            self.log.append({"role": role, "cost": round(cost, 4), "seconds": round(time.time() - started, 1),
                             "opened": sorted(opened), "system": system, "prompt": prompt, "answer": answer})
        return answer, cost, opened


def files_opened(events: list) -> set:
    """The files that an agent has really read, without failed attempts."""
    asked, opened = {}, set()
    for event in events:
        content = event.get("message", {}).get("content") if event.get("type") in ("assistant", "user") else None
        for part in content if isinstance(content, list) else []:
            if part.get("type") == "tool_use" and part.get("name") == "Read":
                asked[part.get("id")] = Path(str(part["input"].get("file_path", ""))).stem
            if part.get("type") == "tool_result" and not part.get("is_error") and part.get("tool_use_id") in asked:
                opened.add(asked[part["tool_use_id"]])
    return opened


class Replay:
    """Finds each answer by its role and exact prompt. So a replay also proves that the prompts did not change."""
    def __init__(self, path: Path):
        self.log = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
        self._left, self._lock = list(self.log), threading.Lock()

    def ask(self, role: str, system: str, prompt: str, schema: dict, folder: Path = None) -> tuple:
        with self._lock:
            for call in self._left:
                if (call["role"], call["system"], call["prompt"]) == (role, system, prompt):
                    self._left.remove(call)
                    return call["answer"], call["cost"], set(call["opened"])
        raise ModelError(f"No recorded answer for: {role}")
