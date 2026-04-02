from langchain_community.document_loaders import CSVLoader


loader = CSVLoader(
    file_path="stu.csv",
    csv_args={
        "delimiter": ",",   #指定分隔符
        "quotechar": "|",   #指定带有分隔符文本的引号包围是单引号还是双引号
        "fieldnames": None
    },
    encoding="utf-8"
)

# documents = loader.load()
# for document in documents:
#     print(type(document),document)

# 懒加载   .lazy_load()   迭代器[Document]
for document in loader.lazy_load():
    print(document)