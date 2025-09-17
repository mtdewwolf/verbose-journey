from __future__ import annotations

from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, Field


class Team(BaseModel):
    id: int
    name: str
    full_name: Optional[str] = None
    conference: Optional[str] = None
    division: Optional[str] = None
    abbreviation: Optional[str] = None


class GameTeamScore(BaseModel):
    team_id: int
    points: Optional[int] = None


class Game(BaseModel):
    id: int
    season: int
    week: Optional[int] = None
    date: Optional[datetime] = None
    status: Optional[str] = None
    home_team_id: int
    visitor_team_id: int
    home_score: Optional[int] = None
    visitor_score: Optional[int] = None
    venue: Optional[str] = None


class UpcomingGames(BaseModel):
    games: List[Game] = Field(default_factory=list)


class Teams(BaseModel):
    teams: List[Team] = Field(default_factory=list)


class Player(BaseModel):
    id: int
    first_name: str
    last_name: str
    position: Optional[str] = None
    position_abbr: Optional[str] = None
    height: Optional[str] = None
    weight: Optional[str] = None
    jersey_number: Optional[str] = None
    college: Optional[str] = None
    experience: Optional[str] = None
    age: Optional[int] = None
    team_id: Optional[int] = None


class Players(BaseModel):
    players: List[Player] = Field(default_factory=list)


