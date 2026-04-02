from langchain_core.prompts import PromptTemplate
from langchain_community.llms.tongyi import Tongyi

prompt_template = PromptTemplate(
    template = "我的邻居姓{lastname},刚生了{gender},你帮我起个名字,简单回答。"
)
model = Tongyi(model="qwen-max")
# 调用.format方法注入信息即可
# prompt_text = prompt_template.format(lastname="康",gender="女儿")
# res = model.invoke(prompt_text)
# print(res)
chain = prompt_template | model
res = chain.invoke({"lastname":"康","gender":"女儿"})
print(res)