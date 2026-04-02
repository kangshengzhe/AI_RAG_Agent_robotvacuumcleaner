"""
总结服务类：用户提问，搜索参考资料，将提问和参考资料提交给模型，让模型总结回复
"""
from typing import List
from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate


# 假设以下模块已正确实现（需自行适配）
from rag.vector_store import VectorStoreService
from utils.prompt_loader import load_rag_prompts
from model.factory import chat_model


def print_prompt(prompt):
    """打印最终发送给模型的Prompt，修复类型不匹配问题"""
    print("=" * 50)
    print("【生成的完整Prompt】")
    # 直接转字符串打印，兼容所有类型
    print(str(prompt))
    print("=" * 50)
    return prompt


class RagSummarizeService:
    def __init__(self, top_k: int = 3):
        """
        初始化RAG总结服务
        :param top_k: 检索返回的最大文档数量，避免Prompt过长
        """
        # 1. 初始化向量存储与检索器
        self.vector_store = VectorStoreService()
        self.retriever = self.vector_store.get_retriever()

        # 2. 加载并初始化Prompt模板（关键修复）
        self.prompt_text = load_rag_prompts()  # 假设返回如："请根据以下参考资料总结问题：{input}\n参考资料：{context}"
        self.prompt_template = PromptTemplate.from_template(self.prompt_text)

        # 3. 初始化模型与链
        self.model = chat_model
        self.chain = self._init_chain()

    def _init_chain(self):
        chain = (
                self.prompt_template
                | print_prompt  # 现在完全兼容
                | self.model
                | StrOutputParser()
        )
        return chain

    def retrieve_docs(self, query: str) -> List[Document]:      # 装着文档的列表
        """检索相关文档（修复方法名与逻辑）"""
        try:
            return self.retriever.invoke(query)
        except Exception as e:      # 如果失败了、报错了，就走到这里
            print(f"文档检索失败: {str(e)}")
            return []

#   因为 context 不是 “所有知识库内容”，而是 跟问题相关的那一小部分资料。
    def _build_context(self, docs: List[Document]) -> str:
        """
        构建干净的上下文字符串（优化：仅保留必要元数据、控制长度）
        :param docs: 检索到的文档列表
        :return: 格式化后的上下文
        """
        if not docs:
            return "未找到相关参考资料"

        context_parts = []
        for idx, doc in enumerate(docs, 1):
            content = doc.page_content.strip()
            # 元数据白名单：仅保留来源、标题（避免泄露敏感信息）
            meta = doc.metadata
            source = meta.get("source", "未知来源")
            title = meta.get("title", "无标题")

            # 格式化每条参考资料
            context_parts.append(
                f"【参考资料{idx}】\n"
                f"来源：{source}\n"
                f"标题：{title}\n"
                f"内容：{content}\n"
            )

        # 拼接所有参考资料，添加分隔符
        return "\n" + "=" * 30 + "\n".join(context_parts) + "\n" + "=" * 30

    def rag_summarize(self, query: str) -> str:
        """
        执行RAG总结主逻辑
        :param query: 用户问题
        :return: 模型总结结果
        """
        # 1. 检索文档
        context_docs = self.retrieve_docs(query)

        # 2. 构建上下文
        context = self._build_context(context_docs)

        # 3. 调用链生成总结
        try:
            return self.chain.invoke({
                "input": query,
                "context": context
            })
        except Exception as e:
            return f"总结失败，请稍后重试。错误信息：{str(e)}"


if __name__ == '__main__':
    # 1. 创建RAG服务（不写死top_k，自动用你配置的k=3）
    rag_service = RagSummarizeService()

    # 2. 你可以随便改问题
    your_question = "扫地机器人如何开机"

    print("=" * 60)
    print("你的问题：", your_question)
    print("=" * 60)

    # 3. 检索文档（自动取配置的 3 条）
    docs = rag_service.retrieve_docs(your_question)
    print("\n【检索到的文档数量】：", len(docs))

    # 4. 看 build_context 到底输出了什么
    context_result = rag_service._build_context(docs)
    print("\n🔥 _build_context 拼接后的资料：\n")
    print(context_result)

    # 5. 看最终AI回答
    final_answer = rag_service.rag_summarize(your_question)
    print("\n✅ AI 最终回答：\n")
    print(final_answer)