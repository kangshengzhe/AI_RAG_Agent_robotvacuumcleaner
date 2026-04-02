from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableWithMessageHistory, RunnableLambda
from langchain_core.documents import Document
from langchain_community.embeddings import DashScopeEmbeddings
import config_data as config
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_community.chat_models.tongyi import ChatTongyi
from vector_stores import VectorStoreService
from file_history_store import get_history
import os
import sys

# 🔥 终极修复1：强制修复系统编码，解决阿里云latin-1中文编码报错
import requests
from urllib3.util import retry
from urllib3 import PoolManager

# 修复请求编码，支持中文
requests.packages.urllib3.disable_warnings()
sys.modules['urllib3'].poolmanager.pool_classes_by_scheme['https'].ConnectionCls.encoding = 'utf-8'


os.environ["LANGCHAIN_HIDE_ERRORS"] = "true"


# 极简打印函数
def print_prompt(prompt):
    print("=" * 20)
    print(prompt.to_string())
    print("=" * 20)
    return prompt


class RagService(object):
    def __init__(self):
        # 初始化向量库
        self.vs = VectorStoreService(embedding=DashScopeEmbeddings(model=config.embedding_model_name))
        self.retriever = self.vs.get_retriever()

        # 提示词模板
        self.prompt = ChatPromptTemplate.from_messages([
            ("system", "以参考资料为主，简洁专业回答。参考资料：{context}"),
            MessagesPlaceholder(variable_name="history"),
            ("user", "{input}")
        ])

        self.llm = ChatTongyi(model=config.chat_model_name)
        self.chain = self.build_chain()

    # 格式化文档
    def format_docs(self, docs: list[Document]):
        return "\n".join([d.page_content for d in docs]) if docs else "无相关参考资料"

    def build_chain(self):
        # 基础链
        base_chain = (
                RunnableLambda(lambda x: {
                    "input": x["input"],
                    "history": x["history"],
                    "context": self.format_docs(self.retriever.invoke(x["input"]))
                })
                | self.prompt
                | RunnableLambda(print_prompt)
                | self.llm
                | StrOutputParser()
        )

        # 记忆链
        return RunnableWithMessageHistory(
            base_chain,
            get_history,
            input_messages_key="input",
            history_messages_key="history"
        )


if __name__ == '__main__':
    service = RagService()
    # 🔥 终极运行：支持中文，无编码报错
    result = service.chain.invoke(
        {"input": "我感觉只能用玄学解释"},
        config={"configurable": {"session_id": "user1"}}
    )
    print(result)