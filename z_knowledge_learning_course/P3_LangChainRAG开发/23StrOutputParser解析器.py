from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_community.chat_models.tongyi import ChatTongyi

parser = StrOutputParser()
model = ChatTongyi(model="qwen3-max")
prompt = PromptTemplate.from_template(
    "我邻居姓：{lastname},刚生了{gender},请起名，进告知我名字，无需其他内容"
)

chain = prompt | model | parser | model | parser

res = chain.invoke({"lastname":"康","gender":"女儿"})
print(res)
print(type(res))