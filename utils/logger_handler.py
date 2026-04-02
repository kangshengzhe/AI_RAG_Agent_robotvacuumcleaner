import logging
from utils.path_tool import get_abs_path
import os
from datetime import datetime

# 日志保存的根目录
LOG_ROOT = get_abs_path("logs")

# 确保日志的目录存在
os.makedirs(LOG_ROOT, exist_ok=True)

# 日志的格式配置  error info debug
DEFAULT_LOG_FORMAT = logging.Formatter(
    '%(asctime)s - %(name)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s'
)
# 时间 - 日志名 - 级别(INFO/ERROR) - 文件名:行号 - 消息内容
# 2025-04-02 10:00:00 - agent - INFO - file_handler.py:20 - 读取文件成功

"""
定义函数，接收 4 个参数
创建 logger，设置级别
创建控制台 handler → 打印到屏幕
创建文件 handler → 写入日志文件
把两个 handler 绑到 logger → 返回使用
"""
def get_logger(
        name: str = "agent",
        console_level: int = logging.INFO,
        file_level: int = logging.DEBUG,
        log_file = None,
) -> logging.Logger:
    logger = logging.getLogger(name)       # 创建一个日志器
    logger.setLevel(logging.DEBUG)         # 最低记录 DEBUG 级别信息,详细调试,比 DEBUG 高的所有级别都能记录

    # 避免重复添加Handler
    if logger.handlers:
        return logger

    # 控制台Handler,console_handler 管屏幕显示

    console_handler = logging.StreamHandler()
    console_handler.setLevel(console_level)
    console_handler.setFormatter(DEFAULT_LOG_FORMAT)

    logger.addHandler(console_handler)

    # 文件Handler,file_handler 管文件保存

    if not log_file:  # 日志文件的存放路径
        log_file = os.path.join(LOG_ROOT, f"{name}_{datetime.now().strftime('%Y%m%d')}.log")
    file_handler = logging.FileHandler(log_file, encoding='utf-8')
    file_handler.setLevel(file_level)
    file_handler.setFormatter(DEFAULT_LOG_FORMAT)

    logger.addHandler(file_handler)

    return logger
logger = get_logger()
logger.debug("最详细的调试信息，只写文件，不打控制台")
logger.info("普通运行信息，控制台+文件都打")
logger.warning("警告信息，比如数据没找到")
logger.error("错误信息，比如文件读取失败")