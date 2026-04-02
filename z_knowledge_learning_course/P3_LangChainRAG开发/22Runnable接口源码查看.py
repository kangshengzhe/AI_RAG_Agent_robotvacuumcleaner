from langchain_core.prompts import PromptTemplate
from langchain_community.llms.tongyi import Tongyi

# 1. 定义Prompt（如果需要传变量，保留{变量名}；无变量则直接写内容）
prompt = PromptTemplate.from_template("你是一个AI助手，请用简洁的语言回答问题：{question}")

# 2. 初始化通义千问模型（无需传api_key，自动读取环境变量DASHSCOPE_API_KEY）
model = Tongyi(model="qwen-max")  # 你环境配好的话，这样写完全没问题

# 3. 修正链式调用逻辑（核心！原写法prompt|model|prompt|model会报错）
# 正确逻辑：Prompt渲染→模型生成，单链路即可
chain = prompt | model

# 4. 正确调用invoke（必须传参，即使Prompt无变量也要传{}）
# 有变量传{"question": "你的问题"}，无变量传{}
invoke_result = chain.invoke({"question": "什么是LangChain？"})
print("invoke调用结果：\n", invoke_result)

# 5. 正确调用stream（需要遍历生成器才能看到输出）
print("\nstream调用结果：")
for chunk in chain.stream({"question": "什么是LangChain？"}):
    print(chunk, end="", flush=True)  # 实时输出，不换行

# 6. 打印chain的类型
print("\n\nchain的类型：", type(chain))