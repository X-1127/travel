import os
from dotenv import load_dotenv
from langchain_deepseek import ChatDeepSeek
from langchain.agents import create_agent
from langgraph.checkpoint.memory import MemorySaver
from tools import get_weather, search_hotels, plan_itinerary
from prompts import SYSTEM_PROMPT

load_dotenv()

# 初始化 DeepSeek 模型
llm = ChatDeepSeek(
    model="deepseek-chat",
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url=os.getenv("DEEPSEEK_BASE_URL"),
    temperature=0.7,
)

tools = [get_weather, search_hotels, plan_itinerary]

# 创建内存检查点（用于保存对话状态）
memory = MemorySaver()

# 注意：新版 create_react_agent 参数为 prompt（而非 state_modifier）
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=SYSTEM_PROMPT,  # 注意，参数名可能叫 system_prompt
    checkpointer=memory,
)

def run_agent(user_input: str, thread_id: str = "default_user") -> str:
    """
    运行 agent 并返回响应内容。
    thread_id 用于区分不同用户的对话线程。
    """
    config = {"configurable": {"thread_id": thread_id}}
    
    # 收集流式输出中的最后一条 AI 回复
    final_response = ""
    for event in agent.stream(
        {"messages": [("user", user_input)]},
        config=config,
        stream_mode="values"
    ):
        if "messages" in event:
            last_msg = event["messages"][-1]
            # 根据不同版本的消息类型判断
            if hasattr(last_msg, "type") and last_msg.type == "ai":
                final_response = last_msg.content
            elif hasattr(last_msg, "role") and last_msg.role == "assistant":
                final_response = last_msg.content
    return final_response