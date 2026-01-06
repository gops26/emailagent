from .state import EmailAgent
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import SystemMessage, HumanMessage
from langchain.agents import create_agent
from .prompts import prompt
from langchain_ollama import ChatOllama
from .tools import load_composio_tools
import asyncio


MODEL_NAME = "deepseek-r1:1.5b"

def generate_response(state: EmailAgent):
    try:
        tools = asyncio.run(load_composio_tools()) 
        model = ChatOllama(model=MODEL_NAME).bind_tools(tools)
        prompt_template = ChatPromptTemplate.from_messages([
            SystemMessage(content=prompt),
            ("user", "{user_input}")
        ])
        chain = prompt_template | model
        input_content = HumanMessage(content=state["user_input"])
        response =  model.invoke(input=state["user_input"])
        return {"messages": list(state["messages"] + [response])}
    except Exception as e:
        print(e)
        raise e

def decide_tools(state:EmailAgent):
    """returns when to end"""
    if not state["messages"]:
        return "continue"
    
    if hasattr(state["messages"][-1], "tool_calls"):
        return "end"
    else:
        return "continue"