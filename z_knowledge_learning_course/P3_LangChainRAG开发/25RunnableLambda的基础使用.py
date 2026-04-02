from langchain_core.output_parsers import StrOutputParser,JsonOutputParser
from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableLambda

# 创建所需的解析器
str_parser = StrOutputParser()
json_parser = JsonOutputParser()

# 模型建立
model = ChatTongyi(model="qwen3-max")

# 第一个提示词模板
first_prompt = PromptTemplate.from_template(
    "我邻居姓：{lastname},刚生了{gender},请起名，告知我名字，"
    "并封装为JSON格式返回给我。要求key是name，value就是你起的名字，请严格遵守格式要求"
)

# 第二个提示词模板
second_prompt = PromptTemplate.from_template(
    "姓名:{name},请帮我解析含义"
)

# 函数的入参：AIMessage -> dict   ({"name":"xxx"})
my_func = RunnableLambda(lambda ai_msg:{"name": ai_msg.content})
chain = first_prompt | model | my_func | second_prompt | model | str_parser

for chunk in chain.stream({"lastname":"康","gender":"女儿"}):
    print(chunk,end="",flush=True)
