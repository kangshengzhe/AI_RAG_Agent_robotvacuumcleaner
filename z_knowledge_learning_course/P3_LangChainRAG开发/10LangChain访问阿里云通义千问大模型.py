from langchain_community.llms.tongyi import Tongyi
# 不用qwen3-max,因为qwen3-max是聊天模型，qwen-max是大语言模型
model = Tongyi(model="qwen-max")
res = model.invoke(input="你是谁呀能做什么？")
print(res)