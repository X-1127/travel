from agent import run_agent

def main():
    print("🤖 AI旅行助手已启动！输入您的问题，或输入 '退出' 结束对话。")
    # 这里简化使用固定 thread_id，实际可按用户会话管理
    thread_id = "travel_session_001"
    
    while True:
        user_input = input("\n👤 您: ")
        if user_input.lower() in ["退出", "结束", "exit", "quit"]:
            print("👋 感谢使用，祝您旅途愉快！")
            break
        
        try:
            response = run_agent(user_input, thread_id=thread_id)
            print(f"\n🤖 助手: {response}")
        except Exception as e:
            print(f"⚠️ 出错: {e}")

if __name__ == "__main__":
    main()