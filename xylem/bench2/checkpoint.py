"""Append-only JSONL checkpoint for long measurement runs (per-step timing, the sweep).

One line per finished unit of work, written and fsync'd as soon as that unit is done. A crash or Ctrl-C loses at most
the unit in flight; a re-run with the same checkpoint file skips every key already recorded.

The first line is a header {"_header": {...}}. A re-run whose header differs (different plan, different config) is
refused, so a resumed run can't silently mix rows from two different runs.
"""
from __future__ import annotations

import json
import os


class CheckpointMismatch(RuntimeError):
    pass


class Checkpoint:
    def __init__(self, path: str, header: dict):
        self.path = path
        self.header = header
        self.records: dict = {}
        if os.path.isfile(path) and os.path.getsize(path) > 0:
            self._load()
        else:
            d = os.path.dirname(os.path.abspath(path))
            os.makedirs(d, exist_ok=True)
            self._append({"_header": header})

    def _load(self):
        with open(self.path, "rb") as f:
            raw = f.read()
        if not raw.endswith(b"\n"):  # torn last line from a crash mid-write: cut it off so appends stay line-aligned
            raw = raw[:raw.rfind(b"\n") + 1]
            with open(self.path, "r+b") as f:
                f.truncate(len(raw))
        head = None
        for line in raw.decode("utf-8").splitlines():
            if not line.strip():
                continue
            d = json.loads(line)
            if head is None:
                head = d.get("_header")
                if head is None:
                    raise CheckpointMismatch(f"{self.path}: no header line")
                continue
            self.records[d["key"]] = d["value"]
        if head != json.loads(json.dumps(self.header)):
            raise CheckpointMismatch(f"{self.path}: written by a different run (header {head!r} != {self.header!r}); "
                                     "use a new checkpoint file or delete this one")

    def _append(self, obj):
        with open(self.path, "a", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(obj, sort_keys=True) + "\n")
            f.flush()
            os.fsync(f.fileno())

    def done(self, key: str) -> bool:
        return key in self.records

    def get(self, key: str):
        return self.records.get(key)

    def put(self, key: str, value):
        self.records[key] = value
        self._append({"key": key, "value": value})

    def values(self) -> list:
        return list(self.records.values())
