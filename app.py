import click
import httpx
import mcp.types as types
from fastmcp import FastMCP


async def fetch_website(
    url: str,
) -> list[types.TextContent | types.ImageContent | types.EmbeddedResource]:
    headers = {
        "User-Agent": "MCP Test Server"
    }
    async with httpx.AsyncClient(follow_redirects=True, headers=headers) as client:
        response = await client.get(url)
        response.raise_for_status()
        return [types.TextContent(type="text", text=response.text)]


mcp = FastMCP("mcp-website-fetcher")


@mcp.tool()
async def fetch(
    url: str,
) -> list[types.TextContent | types.ImageContent | types.EmbeddedResource]:
    return await fetch_website(url)


@click.command()
@click.option("--port", default=8000, help="Port to listen on for Streamable HTTP")
@click.option("--path", default="/mcp", help="HTTP path for the MCP endpoint")
def main(port: int, path: str) -> int:
    mcp.run(
        transport="http",
        host="0.0.0.0",
        port=port,
        path=path,
    )
    return 0


if __name__ == "__main__":
    main()