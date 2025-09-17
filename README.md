### NFL Research Prediction Toolkit

This repository scaffolds a data collection and exploration toolkit for predicting winners of upcoming NFL games. It includes:

- Local JSON storage for teams and games
- A simple Python library with data models and provider interfaces
- A CLI to preview upcoming games from stored JSON

#### Quick start

1) Ensure Python 3.10+ is installed.
2) (Optional) Create and activate a virtual environment.
3) Run the CLI to preview stored data after fetching via MCP.

Examples:

```bash
python -m nfl_research.cli preview --data-dir data/nfl
# list players (filter by team abbreviation or position)
python -m nfl_research.cli players --data-dir data/nfl --team-abbr SF --position QB --limit 50
```

#### Data flow

- Data is fetched via the connected MCP server and saved into `data/nfl/teams.json` and `data/nfl/games.json`.
- The CLI reads from these JSON files via the `LocalJsonProvider`.

#### Next steps

- Add additional features such as injury reports, betting lines, ELO ratings, travel/rest factors, and player level metrics to improve prediction quality.


