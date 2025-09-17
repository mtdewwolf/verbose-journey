from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path
from typing import Optional, List

from .models import Teams, UpcomingGames, Players


class DataProvider(ABC):
    @abstractmethod
    def load_teams(self) -> Teams:
        raise NotImplementedError

    @abstractmethod
    def load_upcoming_games(self) -> UpcomingGames:
        raise NotImplementedError

    @abstractmethod
    def load_players(self) -> Players:
        raise NotImplementedError


class LocalJsonProvider(DataProvider):
    def __init__(self, data_dir: str | Path):
        self.data_dir = Path(data_dir)

    def _read_json(self, filename: str) -> Optional[dict]:
        path = self.data_dir / filename
        if not path.exists():
            return None
        import json

        with path.open("r", encoding="utf-8") as f:
            return json.load(f)

    def load_teams(self) -> Teams:
        payload = self._read_json("teams.json") or {"teams": []}
        return Teams.model_validate(payload)

    def load_upcoming_games(self) -> UpcomingGames:
        payload = self._read_json("games.json") or {"games": []}
        return UpcomingGames.model_validate(payload)

    def load_players(self) -> Players:
        # Load base players.json if present
        base = self._read_json("players.json") or {"players": []}
        players: List[dict] = list(base.get("players", []))

        # Also merge any chunk files under players/*.json
        chunks_dir = self.data_dir / "players"
        if chunks_dir.exists() and chunks_dir.is_dir():
            for chunk_file in sorted(chunks_dir.glob("*.json")):
                chunk = {}
                try:
                    with chunk_file.open("r", encoding="utf-8") as f:
                        import json

                        chunk = json.load(f)
                except Exception:
                    continue
                chunk_players = chunk.get("players", [])
                if isinstance(chunk_players, list):
                    players.extend(chunk_players)

        # Deduplicate by player id, keeping first occurrence
        dedup: dict[int, dict] = {}
        for p in players:
            pid = p.get("id")
            if isinstance(pid, int) and pid not in dedup:
                dedup[pid] = p

        return Players.model_validate({"players": list(dedup.values())})


