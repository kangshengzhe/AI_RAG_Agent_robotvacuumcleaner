import json
d = {
    "name":"周杰伦",
    "age":18,
    "gender":"男"
}

s = json.dumps(d,ensure_ascii=False)
print(s)

l = [
    {
    "name":"周杰伦",
    "age":18,
    "gender":"男"
    },
    {
    "name":"张三",
    "age":22,
    "gender":"男"
    },
    {
    "name":"小红",
    "age":16,
    "gender":"女"
    }
]
print(json.dumps(l,ensure_ascii=False))

json_str = '{"name": "周杰伦", "age": 18, "gender": "男"}'
json_array_str = '[{"name": "周杰伦", "age": 18, "gender": "男"}, {"name": "张三", "age": 22, "gender": "男"}, {"name": "小红", "age": 16, "gender": "女"}]'
res_dict = json.loads(json_str)
print(res_dict,type(res_dict))

res_list = json.loads(json_array_str)
print(res_list,type(res_list))