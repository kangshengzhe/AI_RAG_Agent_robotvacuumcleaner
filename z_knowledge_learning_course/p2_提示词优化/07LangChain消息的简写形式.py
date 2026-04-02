from langchain_community.chat_models.tongyi import ChatTongyi


# 得到模型对象
model = ChatTongyi(model="qwen3-max")

#准备消息列表
message = [
    # (角色,内容)   角色：system/human/ai
    ("system","你是一个边塞诗人"),
    ("human","写一首唐诗"),
    ("ai","锄禾日当午，汗滴禾下土，谁之盘中餐，粒粒皆辛苦"),
    ("human","按照你上一个回复格式，再写一首唐诗")
]

# 调用stream流式执行
res = model.stream(input=message)

# for循环迭代打印输出,通过.content来获取到内容
for chunk in res:
    print(chunk.content,end="",flush=True)
