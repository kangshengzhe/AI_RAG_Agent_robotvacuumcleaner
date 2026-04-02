# 1. 文件去重配置
md5_path = "./md5.txt"


# 2. Chroma 向量库配置
collection_name = "rag"                # 向量库的表名
persist_directory = "./chroma_db"      # 向量库存储路径


# 3. 文本分割配置
chunk_size = 1000                      # 每个文本块的最大长度（1000个字符）
chunk_overlap = 100                    # 文本块之间的重叠长度（100个字符）
separators = ["\n\n", "\n", ",", "!", "?", "。", "！", "？", ""]
max_split_char_number = 1000           # 文本分割阈值（和chunk_size一致）


# 4. 向量检索配置
top_k = 2

# 5. 大模型配置
embedding_model_name = "text-embedding-v4"   # 向量嵌入模型（阿里通义）
chat_model_name = "qwen3-max"                # 对话大模型（阿里通义）

session_config = {
    "configurable":{
        "session_id":"user_001",             # 用户会话ID，对应聊天记录文件夹
    }
}