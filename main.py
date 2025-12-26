from fastmcp import FastMCP


mcp = FastMCP()


@mcp.tool
def random_number() -> int:
    """Generate a random number between 1 and 100."""
    import random

    return random.randint(1, 100)


if __name__ == "__main__":
    mcp.run(transport='http', host='0.0.0.0', port=8000)
