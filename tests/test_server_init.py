import asyncio
import sys

try:
    from src.server import mcp
except ImportError:
    # Allow running from inside src or root
    sys.path.append(".")
    from src.server import mcp

async def main():
    tools = await mcp.list_tools()
    print("Found tools:")
    for tool in tools:
        print(f"- {tool.name}")

if __name__ == "__main__":
    asyncio.run(main())
