AI 旅行助手

基于 **LangChain** + **DeepSeek API** + **Chainlit** 构建的智能旅行规划助手。能够主动询问用户旅行需求（目的地、天数、人数、预算等），模拟查询天气和酒店，并生成个性化行程规划。

## ✨ 功能特点

- 🤖 **智能对话**：使用 DeepSeek 大语言模型，自然理解用户意图
- 🧠 **ReAct Agent**：自动判断何时需要查询天气、搜索酒店或生成行程
- 📋 **主动提问**：自动收集缺失的关键信息（人数、天数、预算等）
- 🌐 **Web 界面**：基于 Chainlit 的现代化聊天界面，开箱即用
- 🔧 **可扩展**：天气和酒店接口已预留真实 API 接入位置

## 🛠️ 技术栈

- Python 3.10+
- LangChain 1.0+ / LangGraph
- DeepSeek API（兼容 OpenAI 协议）
- Chainlit 1.0+（前端界面）
- python-dotenv（环境变量管理）

## 📦 安装与配置

### 1. 克隆仓库

```bash
git clone https://github.com/X-1127/travel-assistant.git
cd travel-assistant
2. 创建虚拟环境（推荐）
bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
3. 安装依赖
bash
pip install -r requirements.txt
4. 配置 API 密钥
复制 .env.example 为 .env，并填入你的 DeepSeek API Key：

env
DEEPSEEK_API_KEY=your_deepseek_api_key_here
DEEPSEEK_BASE_URL=https://api.deepseek.com/v1
如果没有 .env.example，请手动创建 .env 文件。

5. 运行
命令行版本（纯文本交互）
bash
python main.py
Web 界面版本（推荐）
bash
chainlit run chainlit_app.py -w
浏览器会自动打开 http://localhost:8000。

🗂️ 项目结构
text
.
├── .env                  # API 密钥（不提交到 Git）
├── .gitignore            # Git 忽略文件
├── requirements.txt      # Python 依赖
├── tools.py              # 工具函数（天气、酒店、行程规划）
├── prompts.py            # 系统提示词
├── agent.py              # Agent 核心逻辑（基于 LangGraph）
├── chainlit_app.py       # Chainlit Web 前端入口
├── main.py               # 命令行交互入口
└── README.md             # 本文件
🔧 自定义与扩展
接入真实天气 API
编辑 tools.py 中的 get_weather 函数，替换模拟数据为真实 HTTP 请求。

接入真实酒店 API
同样修改 search_hotels 函数，调用携程、Booking.com 等 API。

调整提示词
修改 prompts.py 中的 SYSTEM_PROMPT 即可改变 Agent 的行为风格。

📄 许可证
MIT License

🤝 贡献
欢迎提交 Issue 或 Pull Request。

🙏 致谢
LangChain

DeepSeek

Chainlit