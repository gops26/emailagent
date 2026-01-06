from agent import app


res = app.invoke({"user_input":"send a email to ``annai.adhuragam@gmail.com`` with content ```hi```","messages":[]})
print(res)

# from composio import Composio
# from langchain.agents import create_agent
# from langchain_ollama import ChatOllama

# # Initialize Composio
# composio = Composio(api_key="ak_5suYlN92ldYPLm7G0oSm")

# external_user_id = "pg-test-baad7476-63b1-43c8-8980-3cf47519cdf3"

# # Create a tool router session
# session = composio.create(
#     user_id=external_user_id,
# )

# # Get tools from the session (native)
# tools = session.tools()

# # Initialize LangChain model
# model = ChatOllama(model="gpt-oss:20b-cloud")

# # Create agent
# agent = create_agent(
#     tools=tools,
#     model=model,
# )

# # Run the agent
# result = agent.invoke(
#     {
#         "messages": [
#             {
#                 "role": "user",
#                 "content": "Send an email to annai.adhuragam@gmail.com with the subject 'Hello from Composio' and the body 'This is a test email!'",
#             }
#         ]
#     }
# )

# print("✅ Email sent successfully!")
# print(result)
# -----------------------------------------------------------
# import asyncio
# from composio import Composio
# from langchain_mcp_adapters.client import MultiServerMCPClient
# from langchain.agents import create_agent
# from langchain_ollama import ChatOllama

# # Initialize Composio
# composio = Composio(api_key="ak_5suYlN92ldYPLm7G0oSm")

# external_user_id = "pg-test-baad7476-63b1-43c8-8980-3cf47519cdf3"

# # Create a tool router session
# session = composio.create(
#     user_id=external_user_id,
# )

# # Create MCP client
# async def main():
#     mcp_client = MultiServerMCPClient(
#         {
#             "composio": {
#                 "transport": "streamable_http",
#                 "url": session.mcp.url,
#                 "headers": session.mcp.headers,
#             }
#         }
#     )

#     # Get tools from MCP
#     tools = await mcp_client.get_tools()

#     # Initialize LangChain model
#     model = ChatOllama(model="gpt-oss:20b-cloud")

#     # Create agent
#     agent = create_agent(
#         tools=tools,
#         model=model,
#     )

#     # Run the agent
#     result = await agent.ainvoke(
#         {
#             "messages": [
#                 {
#                     "role": "user",
#                     "content": "Send an email to manisk1021@gmail.com with the content ```hi gay```",
#                 }
#             ]
#         }
#     )

#     print("✅ Email sent successfully!")
#     print(result)

# asyncio.run(main())


# async def main():
#     mcp_client = MultiServerMCPClient(
#         {
#             "composio": {
#                 "transport": "streamable_http",
#                 "url": session.mcp.url,
#                 "headers": session.mcp.headers,
#             }
#         }
#     )

#     # Get tools from MCP
#     tools = await mcp_client.get_tools()
#     return tools

# tools =asyncio.run(main())
# print(tools)