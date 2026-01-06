from utils.state import EmailAgent
from utils.nodes import generate_response,decide_tools
from utils.tools import load_composio_tools
from langgraph.graph import StateGraph,START,END
from langgraph.prebuilt import ToolNode
import IPython

tool_node = ToolNode(load_composio_tools())
graph = StateGraph(EmailAgent)
graph.add_node("generate",generate_response)
graph.add_node("tools",tool_node)

graph.add_edge(START,"generate")
graph.add_edge("generate","tools")

graph.add_conditional_edges(
    "tools",
    decide_tools,
    {
        "continue":"tools",
        "end":END
    }
)

app = graph.compile()
