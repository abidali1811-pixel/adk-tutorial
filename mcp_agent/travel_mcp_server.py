"""A small MCP server, written by us.

Anyone can write an MCP server: here, two tools in plain Python. Vendors
(Google, GitHub, Canva, ...) publish servers for their own products the same
way. The protocol is what makes them interchangeable: any MCP client (an ADK
agent, Claude, an IDE) can ask this server "what tools do you have?" and call
them, without custom integration code.

It talks over stdio (standard input/output): the agent starts this file as a
subprocess and exchanges JSON-RPC messages with it.

Run by itself to check it starts:  uv run python travel_mcp_server.py   (Ctrl+C to stop)
"""

try:  # mcp 2.x
    from mcp.server import MCPServer
except ImportError:  # mcp 1.x called the same class FastMCP
    from mcp.server.fastmcp import FastMCP as MCPServer

server = MCPServer("travel-tools")

# Demo rates, not live. A real server would call an exchange-rate API here.
RATES_TO_INR = {"INR": 1.0, "USD": 88.0, "EUR": 102.0, "IDR": 0.0054, "AED": 24.0, "THB": 2.7}


@server.tool()
def convert_currency(amount: float, from_currency: str, to_currency: str) -> dict:
    """Converts an amount between currencies using fixed demo rates.

    Args:
        amount: The amount to convert.
        from_currency: ISO code of the source currency, e.g. INR.
        to_currency: ISO code of the target currency, e.g. IDR.
    """
    src, dst = from_currency.upper(), to_currency.upper()
    if src not in RATES_TO_INR or dst not in RATES_TO_INR:
        return {"status": "error", "error_message": f"Supported: {', '.join(RATES_TO_INR)}"}
    value = amount * RATES_TO_INR[src] / RATES_TO_INR[dst]
    return {"status": "success", "result": round(value, 2), "note": "demo rates, not live"}


@server.tool()
def packing_list(climate: str, days: int) -> dict:
    """Suggests a packing list for a trip.

    Args:
        climate: One of: tropical, cold, temperate.
        days: Length of the trip in days.
    """
    base = ["passport/ID", "phone charger", "medicines", f"{min(days, 7)} sets of clothes"]
    extra = {
        "tropical": ["sunscreen", "light cotton clothes", "umbrella"],
        "cold": ["thermal layers", "jacket", "gloves"],
        "temperate": ["light jacket", "comfortable shoes"],
    }.get(climate.lower(), [])
    return {"status": "success", "items": base + extra}


if __name__ == "__main__":
    server.run()  # stdio transport by default
