from mcp.server import MCPServer
from statistics import Statistics
from player_reader import PlayerReader

URL = "https://studies.cs.helsinki.fi//nhlstats/2024-25/players.txt"
stats = Statistics(PlayerReader(URL))

mcp = MCPServer("NHL-tilastot")


@mcp.tool()
def top_scorers(how_many: int) -> list[str]:
    """Return the players with the most points in the NHL 2024-25 season."""
    return [str(player) for player in stats.top_scorers(how_many)]

@mcp.tool()
def team_player(team_name: str) -> list[str]:
    '''Return the players of the given team.'''
    return [str(player) for player in stats.team(team_name)]


if __name__ == "__main__":
    mcp.run()
