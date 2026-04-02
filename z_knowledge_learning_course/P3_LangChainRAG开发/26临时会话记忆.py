# 导入必要的库
from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables.history import RunnableWithMessageHistory

# 2. 初始化通义千问模型
model = ChatTongyi(
    model="qwen-max",  # 正确的模型名称
    temperature=0.1
)

# 3. 构建聊天提示模板
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "你需要根据会话历史回应用户的问题，只需要给出答案即可。"),
        MessagesPlaceholder(variable_name="chat_history"),
        ("human", "{input}")
    ]
)

# 4. 输出解析器
str_parser = StrOutputParser()


# 5. 修复prompt打印函数（兼容所有版本）
def print_prompt(full_prompt):
    """打印完整的提示词，兼容所有LangChain版本"""
    print("=" * 20, "完整提示词内容", "=" * 20)
    # 通用方式：遍历消息并打印（所有版本都支持）
    for msg in full_prompt.messages:
        print(f"[{msg.type}] {msg.content}")
    print("=" * 40)
    return full_prompt


# 6. 构建基础链
base_chain = prompt | print_prompt | model | str_parser

# 7. 会话历史存储
store = {}


def get_history(session_id: str) -> InMemoryChatMessageHistory:
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]


# 8. 构建带会话历史的链
conversation_chain = RunnableWithMessageHistory(
    base_chain,
    get_session_history=get_history,
    input_messages_key="input",
    history_messages_key="chat_history",
)

if __name__ == '__main__':
    # 配置会话ID
    config = {"configurable": {"session_id": "user_001"}}

    # 测试多轮对话
    res1 = conversation_chain.invoke({"input": "小明有2个猫"}, config=config)
    print("第一次回答：", res1, "\n")

    res2 = conversation_chain.invoke({"input": "小刚有1个狗"}, config=config)
    print("第二次回答：", res2, "\n")

    res3 = conversation_chain.invoke({"input": "总共有几只宠物"}, config=config)
    print("第三次回答：", res3, "\n")