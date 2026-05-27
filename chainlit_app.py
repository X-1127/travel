import chainlit as cl
from agent import run_agent

@cl.on_chat_start
async def start():
    # 获取当前会话的唯一ID（由Chainlit管理，同一浏览器标签页保持不变）
    session_id = cl.context.session.id
    cl.user_session.set("thread_id", session_id)
    await cl.Message(
        content="✈️ 您好！我是您的AI旅行助手。请告诉我您的旅行计划（目的地、天数、人数、预算等），我会为您规划行程。"
    ).send()

@cl.on_message
async def main(message: cl.Message):
    thread_id = cl.user_session.get("thread_id")
    # run_agent 是同步函数，用 make_async 包装避免阻塞事件循环
    response = await cl.make_async(run_agent)(message.content, thread_id=thread_id)
    await cl.Message(content=response).send()