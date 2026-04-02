import os
import random
import csv
from langchain_core.tools import tool
from rag.rag_service import RagSummarizeService
from utils.config_handler import agent_conf
from utils.path_tool import get_abs_path
from utils.logger_handler import logger

# 初始化RAG服务
rag = RagSummarizeService()

# 定义常量（避免重名警告）
USER_ID_LIST = ["1001", "1002", "1003", "1004", "1005", "1006", "1007", "1008", "1009", "1010"]
MONTH_ARR = ["2025-01", "2025-02", "2025-03", "2025-04", "2025-05", "2025-06",
             "2025-07", "2025-08", "2025-09", "2025-10", "2025-11", "2025-12"]

# 全局外部数据存储
external_data = {}


@tool(description="从向量存储中检索参考资料")
def rag_summarize(query: str) -> str:
    """工具：RAG摘要检索"""
    return rag.rag_summarize(query)


@tool(description="获取指定城市的天气，以信息字符串的形式返回")
def get_weather(city: str) -> str:
    """工具：获取天气"""
    return f"城市{city}天气为晴天，气温26摄氏度，空气湿度50%，南风一级，AQI21，最近6小时降雨概率极低"


@tool(description="获取用户所在城市的名称，以纯字符串的形式返回")
def get_user_location() -> str:
    """工具：获取城市"""
    return random.choice(["深圳", "合肥", "杭州"])


@tool(description="获取用户的ID，以纯字符串形式返回")
def get_user_id() -> str:
    """工具：获取用户ID"""
    return random.choice(USER_ID_LIST)


@tool(description="获取当前月份，以纯字符串形式返回")
def get_current_month() -> str:
    """工具：获取月份"""
    return random.choice(MONTH_ARR)


def generate_external_data():
    """加载外部CSV数据（修复：规范写法，消除警告）"""
    global external_data
    if external_data:
        return

    try:
        # 获取配置路径
        data_path = agent_conf["external_data_path"]
        external_data_path = get_abs_path(data_path)

        if not os.path.exists(external_data_path):
            raise FileNotFoundError(f"外部数据文件不存在：{external_data_path}")

        # 标准CSV读取
        with open(external_data_path, "r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                uid = row["用户ID"].strip()
                time = row["时间"].strip()

                # 初始化用户字典
                if uid not in external_data:
                    external_data[uid] = {}

                # 存储数据
                external_data[uid][time] = {
                    "特征": row["特征"].strip(),
                    "效率": row["清洁效率"].strip(),
                    "耗材": row["耗材"].strip(),
                    "对比": row["对比"].strip(),
                }
        logger.info("外部数据加载完成")

    except Exception as e:
        logger.error(f"加载外部数据失败：{str(e)}")
        raise


@tool(description="从外部系统获取用户的使用记录，以纯字符串形式返回，如果未检索到返回空字符串")
def fetch_external_data(user_id: str, month: str) -> str:
    """工具：获取外部数据"""
    generate_external_data()
    try:
        data = external_data[user_id][month]
        return str(data)
    except KeyError:
        logger.warning(f"[fetch_external_data]未能检索到用户：{user_id}在{month}的数据")
        return ""


@tool(description="无入参，无返回值，调用后触发中间件自动为报告生成的场景动态注入上下文信息，为后续提示词切换提供上下文信息")
def fill_context_for_report():
    return "fill_context_for_report已调用"