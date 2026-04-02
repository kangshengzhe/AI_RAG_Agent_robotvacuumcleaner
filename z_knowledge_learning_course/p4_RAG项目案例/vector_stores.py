# 1. 导入依赖包
from langchain_chroma import Chroma  # 本地轻量级向量数据库：Chroma
import config_data as config        # 导入你的配置文件（存路径、参数）

# 2. 定义向量存储服务类：专门管「向量库的创建 + 检索」
class VectorStoreService(object):
    # 构造方法：初始化向量库（类被创建时自动执行）
    def __init__(self, embedding):
        # 把「文本转向量的模型」存起来，后面给Chroma用
        self.embedding = embedding

        # ✨ 核心：创建/连接Chroma向量库实例
        self.vector_store = Chroma(
            # 向量库的集合名（相当于数据库的表名）
            collection_name=config.collection_name,
            # 嵌入函数：把文本转成向量的工具（必传！）
            embedding_function=self.embedding,
            # 向量库持久化路径 → 对应你项目里的 chroma_db 文件夹
            persist_directory=config.persist_directory,
        )

    # 3. 获取检索器：RAG流程中用来「查找相似文本」的工具
    def get_retriever(self):
        # 返回向量检索器，方便接入LangChain链式调用
        # search_kwargs={"k": 数字}：指定返回【最相似的k条文本】
        return self.vector_store.as_retriever(search_kwargs={"k":config.top_k})

# 4. 测试代码：单独运行这个文件时执行
if __name__ == '__main__':
    # 导入阿里通义千问的嵌入模型（把中文文本转向量）
    from langchain_community.embeddings import DashScopeEmbeddings
    # 1）创建向量服务实例：传入嵌入模型
    # 2）调用get_retriever()拿到检索器
    retriever = VectorStoreService(DashScopeEmbeddings(model="text-embedding-4")).get_retriever()

    # 测试检索：输入问题，从向量库中找最相似的k条文档片段
    retriever.invoke("我的体重180斤，尺码推荐")