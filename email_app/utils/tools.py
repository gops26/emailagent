from composio import Composio
from composio_langchain import LangchainProvider
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_core.tools import tool, BaseTool
from typing import List
import os
import dotenv

dotenv.load_dotenv()

API_KEY_COMPOSIO = os.environ["API_KEY_COMPOSIO"]
composio = Composio(api_key=API_KEY_COMPOSIO)

external_user_id = "pg-test-baad7476-63b1-43c8-8980-3cf47519cdf3"

session = composio.create(
    user_id=external_user_id
)
import asyncio


async def get_mcp_tools():
    """Async function to fetch tools from MCP"""
    mcp_client = MultiServerMCPClient(
        {
            "composio": {
                "transport": "streamable_http",
                "url": session.mcp.url,
                "headers": session.mcp.headers,
            }
        }
    )

    # Get tools from MCP
    tools = await mcp_client.get_tools()
    return tools


def convert_mcp_to_langchain_tools(mcp_tools) -> List[BaseTool]:
    """Converts MCP tools to LangChain BaseTool format"""
    langchain_tools = []
    for mcp_tool in mcp_tools:
        @tool
        async def tool_wrapper(input: str, tool_name=mcp_tool.name, tool_func=mcp_tool):
            """Dynamically created tool from MCP"""
            result = await tool_func.execute(input)
            return result
        tool_wrapper.name = mcp_tool.name
        tool_wrapper.description = mcp_tool.description or f"Execute {mcp_tool.name}"
        
        langchain_tools.append(tool_wrapper)
    
    return langchain_tools


# Load tools asynchronously for LangGraph
async def load_composio_tools() -> List[BaseTool]:
    """Load Composio tools via MCP for use in LangGraph"""
    mcp_tools = await get_mcp_tools()
    return convert_mcp_to_langchain_tools(mcp_tools)
