from __future__ import annotations

from pathlib import Path
from typing import Optional

import typer
from rich.console import Console
from rich.table import Table

from .providers import LocalJsonProvider
from .models import Players


app = typer.Typer(add_completion=False)
console = Console()


@app.command()
def preview(
    data_dir: str = typer.Option("data/nfl", help="Directory containing teams.json and games.json"),
    limit: Optional[int] = typer.Option(None, help="Limit number of games displayed"),
):
    provider = LocalJsonProvider(data_dir)
    teams = {t.id: t for t in provider.load_teams().teams}
    games = provider.load_upcoming_games().games
    if limit is not None:
        games = games[: limit]

    table = Table(title="Upcoming NFL Games")
    table.add_column("Game ID", justify="right")
    table.add_column("Date")
    table.add_column("Visitor")
    table.add_column("Home")
    table.add_column("Status")

    for g in games:
        home = teams.get(g.home_team_id)
        away = teams.get(g.visitor_team_id)
        home_name = home.full_name or home.name if home else str(g.home_team_id)
        away_name = away.full_name or away.name if away else str(g.visitor_team_id)
        date_str = g.date.isoformat() if g.date else ""
        table.add_row(str(g.id), date_str, away_name, home_name, g.status or "")

    console.print(table)


@app.command()
def players(
    data_dir: str = typer.Option("data/nfl", help="Directory containing players.json and teams.json"),
    team_abbr: Optional[str] = typer.Option(None, help="Filter by team abbreviation (e.g., SF)"),
    position: Optional[str] = typer.Option(None, help="Filter by position (e.g., QB, RB, WR)"),
    name: Optional[str] = typer.Option(None, help="Substring match on first or last name"),
    limit: Optional[int] = typer.Option(50, help="Limit number of players displayed"),
    count_only: bool = typer.Option(False, help="Only show the count of players after filters"),
):
    provider = LocalJsonProvider(data_dir)
    teams = provider.load_teams().teams
    abbr_to_id = {t.abbreviation: t.id for t in teams if t.abbreviation}
    id_to_abbr = {t.id: t.abbreviation for t in teams if t.abbreviation}

    dataset = provider.load_players().players

    if team_abbr:
        team_id = abbr_to_id.get(team_abbr.upper())
        dataset = [p for p in dataset if p.team_id == team_id]

    if position:
        pos_u = position.upper()
        dataset = [
            p for p in dataset
            if (p.position and p.position.upper() == pos_u)
            or (p.position_abbr and p.position_abbr.upper() == pos_u)
        ]

    if name:
        q = name.lower()
        dataset = [p for p in dataset if q in p.first_name.lower() or q in p.last_name.lower()]

    if count_only:
        console.print(f"Players count: {len(dataset)}")
        return

    if limit is not None:
        dataset = dataset[: limit]

    table = Table(title="NFL Players")
    table.add_column("ID", justify="right")
    table.add_column("Name")
    table.add_column("Pos")
    table.add_column("Team")
    table.add_column("Age", justify="right")
    table.add_column("Exp")

    for p in dataset:
        team = id_to_abbr.get(p.team_id, "")
        pos = p.position_abbr or p.position or ""
        table.add_row(
            str(p.id),
            f"{p.first_name} {p.last_name}",
            pos,
            team or "",
            str(p.age) if p.age is not None else "",
            p.experience or "",
        )

    console.print(table)


if __name__ == "__main__":
    app()


