from mcp.server import MCPServer
from statistics import Statistics
from player_reader import PlayerReader
from query_parser import parse

URL = "https://studies.cs.helsinki.fi//nhlstats/2024-25/players.txt"
stats = Statistics(PlayerReader(URL))

mcp = MCPServer("NHL-tilastot")


@mcp.tool()
def top_scorers(how_many: int) -> list[str]:
    """Return the players with the most points in the NHL 2024-25 season."""
    return [str(player) for player in stats.top_scorers(how_many)]

@mcp.tool()
def team_players(team_name: str) -> list[str]:
    '''
    Return all players belonging to the specified NHL team.
    Present the returned players in a Markdown table.
    Include player names and their statistics.
    '''
    return [str(player) for player in stats.team(team_name)]

@mcp.tool()
def query_players(query: str):
    """Search NHL players using the provided query language."""
    matcher= parse(query)
    return [str(player) for player in stats.matches(matcher)]

if __name__ == "__main__":
    mcp.run()
