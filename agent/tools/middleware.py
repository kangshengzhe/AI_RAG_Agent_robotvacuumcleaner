from typing import Callable
from langchain.agents.middleware import wrap_tool_call, before_model, dynamic_prompt
from langchain.tools.tool_node import ToolCallRequest
from langchain_core.messages import ToolMessage
from langgraph.types import Command
from utils.logger_handler import logger
from utils.prompt_loader import load_system_prompts,load_report_prompts


"""
middleware = 中间件 = AI 的小助手
不改动 AI 核心代码，悄悄给 AI 加 3 个功能：
    1监控工具调用（打印用了什么工具、参数）
    2调用 AI 前打印日志
    3动态切换提示词（聊天用普通提示词，生成报告用报告提示词）
"""

from typing import Any
AgentState = dict
Runtime = Any
ModelRequest = Any

# 工具监控函数
@wrap_tool_call
def monitor_tool(
    request: ToolCallRequest,
    handler: Callable[[ToolCallRequest], ToolMessage | Command],
) -> ToolMessage | Command:
    logger.info(f"[tool monitor]执行工具：{request.tool_call['name']}")
    logger.info(f"[tool monitor]传入参数：{request.tool_call['args']}")

    try:
        result = handler(request)
        logger.info(f"[tool monitor]工具{request.tool_call['name']}调用成功")
        if request.tool_call['name'] == "fill_context_report":
            request.runtime.context["report"] = True

        return result
    except Exception as e:
        logger.error(f"{request.tool_call['name']}调用失败，原因：{str(e)}")
        raise e

@before_model
def log_before_model(
    state: AgentState,
    runtime: Runtime,
):
    logger.info(f"[log_before_model]即将调用模型，带有{len(state['messages'])}条消息")   # state['messages'] = 所有的对话记录

    logger.debug(f"[log_before_model]{type(state['messages'][-1]).__name__} | {state['messages'][-1].content}")

    return None

@dynamic_prompt
def report_prompt_swith(request: ModelRequest):
    is_report = request.runtime.context.get("report", False)
    if is_report:
        return load_report_prompts()

    return load_system_prompts()