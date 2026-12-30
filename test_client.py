import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def main():
    params = StdioServerParameters(command="/home/hatch/workspace/cad-venv/bin/python",
                                   args=["/home/hatch/workspace/librecad-mcp/server.py"])
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as s:
            await s.initialize()
            tools = await s.list_tools()
            print("tools:", [t.name for t in tools.tools])
            print(await s.call_tool("new_drawing", {}))
            print(await s.call_tool("three_views_box", {"length":100,"depth":40,"height":50}))
            print(await s.call_tool("add_dimension", {"x1":0,"y1":60,"x2":100,"y2":60}))
            print(await s.call_tool("save_drawing", {"path":"/home/hatch/workspace/your_files/librecad-mcp-test.dxf"}))
            print(await s.call_tool("list_entities", {}))
asyncio.run(main())
