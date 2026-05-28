from fastmcp import FastMCP
import random
import json

mcp = FastMCP("simple calculator server")

@mcp.tool
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b

@mcp.tool
def random_number(start: int, end: int) -> int:
    """Generate a random number between start and end."""
    return random.randint(start, end)

@mcp.resource("info://server")
def server_info() -> str:
    """Return server information."""
    info = {
        "name": "Simple Calculator Server",
        "version": "1.0",
        "description": "A simple server that provides basic calculator functions and random number generation."
    }
    return json.dumps(info, indent=4)

if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0",port=8000)