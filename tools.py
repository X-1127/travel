import json
from langchain.tools import tool
from typing import List, Dict, Optional

# ---------- 模拟数据 ----------
MOCK_WEATHER = {
    "北京": {"2025-06-01": "晴, 22~30°C", "2025-06-02": "多云, 20~28°C"},
    "上海": {"2025-06-01": "小雨, 18~25°C", "2025-06-02": "阴, 19~26°C"},
    "杭州": {"2025-06-01": "晴, 20~28°C", "2025-06-02": "雷阵雨, 21~27°C"},
}

MOCK_HOTELS = {
    "北京": [
        {"name": "北京王府井希尔顿", "price": 1200, "rating": 4.8},
        {"name": "如家精选（天安门）", "price": 450, "rating": 4.2},
    ],
    "上海": [
        {"name": "上海外滩华尔道夫", "price": 2800, "rating": 4.9},
        {"name": "全季酒店（南京路）", "price": 550, "rating": 4.5},
    ],
    "杭州": [
        {"name": "西湖国宾馆", "price": 1800, "rating": 4.7},
        {"name": "汉庭酒店（西湖店）", "price": 350, "rating": 4.0},
    ],
}

# ---------- 工具定义 ----------
@tool
def get_weather(city: str, date: str) -> str:
    """
    查询指定城市在指定日期的天气。
    输入应为城市名称（如“北京”）和日期（YYYY-MM-DD格式）。
    """
    # TODO: 替换为真实天气API调用（例如和风天气、OpenWeatherMap）
    # 示例：response = requests.get(f"https://api.weather.com/v1?city={city}&date={date}")
    
    city = city.strip()
    if city in MOCK_WEATHER and date in MOCK_WEATHER[city]:
        return f"{city} {date} 天气：{MOCK_WEATHER[city][date]}"
    else:
        # 默认返回模拟
        return f"{city} {date} 天气：晴, 20~28°C（模拟数据，暂无精确信息）"

@tool
def search_hotels(city: str, check_in: str, check_out: str, rooms: int, guests: int) -> str:
    """
    根据城市、入住日期、退房日期、房间数和人数搜索酒店。
    返回推荐酒店列表（名称、价格、评分）。
    """
    # TODO: 替换为真实酒店API（如携程、Agoda、Booking.com）
    city = city.strip()
    hotels = MOCK_HOTELS.get(city, [])
    if not hotels:
        return f"抱歉，未找到{city}的酒店信息（模拟数据）"
    
    # 简单过滤（根据人数推荐房间数，模拟逻辑）
    result = f"为您推荐{city}的酒店（入住：{check_in}，退房：{check_out}，{guests}人共{rooms}间房）：\n"
    for h in hotels:
        result += f"- {h['name']}：¥{h['price']}/晚，评分：{h['rating']}\n"
    return result

@tool
def plan_itinerary(destination: str, days: int, budget: float, num_people: int) -> str:
    """
    根据目的地、天数、预算和人数，生成简要行程规划。
    注意：该工具仅返回一个占位描述，真正的详细规划由LLM结合上下文完成。
    """
    # 这里可以调用外部行程规划API，或者让LLM直接做。本工具只是提供结构化输入。
    return f"已收到规划请求：目的地{destination}，{days}天，人均预算{budget}元，共{num_people}人。请根据以上信息生成每日行程。"