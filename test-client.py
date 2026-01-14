import asyncio
from fastmcp import Client

async def main():
    client = Client("server.py")
    async with client:
        result = await client.call_tool("search", {"query": "Python programming"})
        print(result)

if __name__ == "__main__":
    asyncio.run(main())