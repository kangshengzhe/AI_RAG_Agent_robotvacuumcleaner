"""
提示词：用户的提问 + 向量库检索到的参考资料
"""
from langchain_community.chat_models import ChatTongyi
from langchain_core.documents import Document
from langchain_core.runnables import RunnablePassthrough
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


model = ChatTongyi(
    model="qwen-turbo"
)

embeddings = DashScopeEmbeddings(
    model="text-embedding-v4"
)

# 提示词
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "以我提供的已知参考资料为主，简洁和专业的回答用户问题。参考资料：{context}。"),
        ("user", "用户提问：{input}")
    ]
)

# 向量库
vector_store = InMemoryVectorStore(embedding=embeddings)
vector_store.add_texts([
    "减肥就是要少吃多练",
    "在减脂期间吃东西很重要，清淡少油控制卡路里要从运动开始，跑步多做低强度的运动"
])

input_text = "怎么减肥？"

# 检索器
retriever = vector_store.as_retriever(search_kwargs={"k": 2})

# 打印提示词（调试用）
def print_prompt(prompt_val):
    print("===== 最终发送给AI的提示词 =====")
    print(prompt_val.to_string())
    print("=" * 40)
    return prompt_val

# ====================== 修复 2：format_func 必须 return ======================
def format_func(docs: list[Document]):
    if not docs:
        return "无相关资料"

    # 正确拼接文档内容
    return "\n".join([doc.page_content for doc in docs])

# ====================== 修复 3：链条结构正确 ======================
chain = (
    {
        "input": RunnablePassthrough(),
        "context": retriever | format_func  # 检索 → 格式化
    }
    | prompt
    | print_prompt
    | model
    | StrOutputParser()
)

# 执行
res = chain.invoke(input_text)
print("\nAI 回答：", res)