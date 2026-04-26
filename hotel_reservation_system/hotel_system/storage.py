from __future__ import annotations

import json
from pathlib import Path


class JsonStorage:
    def __init__(self, filepath: str) -> None:
        self._filepath = Path(filepath)
        self._filepath.parent.mkdir(parents=True, exist_ok=True)

    def save(self, data: dict) -> None:
        with self._filepath.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    def load(self) -> dict:
        if not self._filepath.exists():
            return {"rooms": [], "guests": [], "reservations": []}

        with self._filepath.open("r", encoding="utf-8") as file:
            return json.load(file)
