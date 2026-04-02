from langchain_chroma import Chroma
from langchain_core.documents import Document
from utils.config_handler import chroma_conf
from model.factory import embed_model
from langchain_text_splitters import RecursiveCharacterTextSplitter
from utils.path_tool import get_abs_path
from utils.file_handler import pdf_loader, txt_loader, listdir_with_allowed_type, get_file_md5_hex
from utils.logger_handler import logger
import os


class VectorStoreService:
    def __init__(self):
        # 1. 初始化Chroma向量库
        self.vector_store = Chroma(
            # 向量库集合名（配置文件读取）
            collection_name=chroma_conf["collection_name"],
            # 嵌入函数：把文本转成向量
            embedding_function=embed_model,
            # 向量库本地存储路径（配置文件读取）
            persist_directory=get_abs_path(chroma_conf["persist_directory"]),
        )
        # 2. 初始化文本切分器
        self.spliter = RecursiveCharacterTextSplitter(
            # 每个文本片段的大小
            chunk_size=chroma_conf["chunk_size"],
            # 片段之间的重叠长度（防止语义断裂）
            chunk_overlap=chroma_conf["chunk_overlap"],
            # 切分分隔符（按换行、句号、逗号切分）
            separators=chroma_conf["separators"],
            # 长度计算函数（默认用len）
            length_function=len,
        )

    def get_retriever(self):
        # 获取检索器：从向量库中找最相关的k条数据
        return self.vector_store.as_retriever(search_kwargs={"k": chroma_conf["k"]})

    def load_document(self):
        """
        从数据文件夹内读取数据文件，转为向量存入向量库
        要计算文件的MD5做去重
        :return: None
        """
        # 1. 获取data目录下所有 允许的文件（PDF/TXT）    allowed_files_path 就是一个列表，里面装着你 data 文件夹里所有 PDF/TXT 文件的完整路径
        allowed_files_path: list[str] = listdir_with_allowed_type(
            get_abs_path(chroma_conf["data_path"]),
            tuple(chroma_conf["allow_knowledge_file_type"]),
        )

        # 2. 遍历每一个知识库文件
        for path in allowed_files_path:
            # 计算文件MD5（唯一标识，判断文件是否已入库）
            md5_hex = get_file_md5_hex(path)

            # 3. 检查MD5：如果文件已处理过，直接跳过
            if self.check_md5_hex(md5_hex):
                logger.info(f"[加载知识库]{path}内容已经存在在知识库里，跳过")
                continue

            try:
                # 4. 读取文件内容（PDF/TXT → Document对象列表）
                #    变量名: 类型 = 赋值    #
                documents: list[Document] = self.get_file_documents(path)

                # 空文件直接跳过
                if not documents:
                    logger.warning(f"[加载知识库]{path}内没有有效文本内容，跳过")
                    continue

                # 5. 文本切分：长文本切成小片段
                split_document: list[Document] = self.spliter.split_documents(documents)

                # 切分后为空直接跳过
                if not split_document:
                    logger.warning(f"[加载知识库]{path}分片后没有有效文本内容，跳过")
                    continue

                # 6. 关键步骤：把切分后的文本 转向量 → 存入向量库
                self.vector_store.add_documents(split_document)

                # 7. 保存MD5：标记文件已处理
                self.save_md5_hex(md5_hex)      # 把 md5_hex 传给 save_md5_hex 的形参 md5_for_check

                logger.info(f"[加载知识库]{path} 内容加载成功")
            # 异常捕获：某个文件加载失败不影响整体
            except Exception as e:
                logger.error(f"[加载知识库]{path}加载失败: {str(e)}", exc_info=True)
                continue

    def check_md5_hex(self, md5_for_check: str):
        # 检查文件是否已经处理过
        md5_file_path = get_abs_path(chroma_conf["md5_hex_store"])
        if not os.path.exists(md5_file_path):
            open(md5_file_path, "w", encoding="utf-8").close()
            return False

        with open(md5_file_path, "r", encoding="utf-8") as f:
            for line in f.readlines():
                line = line.strip()
                if line == md5_for_check:
                    return True
        return False

    def save_md5_hex(self, md5_for_check: str):
        # 保存已处理文件的MD5
        md5_file_path = get_abs_path(chroma_conf["md5_hex_store"])
        with open(md5_file_path, "a", encoding="utf-8") as f:      # 模式是 a = 追加（不会删掉原来的内容）
            f.write(md5_for_check + "\n")

    def get_file_documents(self, read_path: str):
        # 读取不同格式的文件
        if read_path.endswith("txt"):
            return txt_loader(read_path)
        if read_path.endswith("pdf"):
            return pdf_loader(read_path)
        return []


