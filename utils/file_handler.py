import os
import hashlib
from utils.logger_handler import logger
from langchain_core.documents import Document
from langchain_community.document_loaders import PyPDFLoader,TextLoader


def get_file_md5_hex(filepath: str):  # 获取文件的md5的十六进制字符串
    if not os.path.exists(filepath):
        logger.error(f"[md5计算]文件{filepath}不存在")
        return

    if not os.path.isfile(filepath):
        logger.error(f"[md5计算]路径{filepath}不是文件")
        return

    md5_obj = hashlib.md5()

    chunk_size = 4096  # 4KB分片，避免文件过大爆内存
    try:
        with open(filepath, "rb") as f:  # 必须二进制读取，"rb"：read（读） + binary（二进制）
            while chunk := f.read(chunk_size):
                md5_obj.update(chunk)    # update() = 累计、累加、合并计算

            """
            chunk = f.read(chunk_size)
            while chunk:

                md5_obj.update(chunk)
                chunk = f.read(chunk_size)

            """
        return md5_obj.hexdigest()
    except Exception as e:      # 语法意思：如果上面任何一步出错了（比如文件损坏、权限不够），立刻跑到这里来！
        logger.error(f"计算文件{filepath}失败， {str(e)}")
        return None

def listdir_with_allowed_type(path: str, allowed_types: tuple[str]):
    files = []

    if not os.path.isdir(path):
        logger.error(f"{path}不是文件夹")
        return []

    for f in os.listdir(path):      # os.listdir(path) → 列出文件夹里所有文件名
        if f.endswith(allowed_types):
            files.append(os.path.join(path, f))      # os.path.join(path, f) → 把文件夹路径 + 文件名拼在一起

    return tuple(files)      # 列表 []、元组 ()     元组一旦创建，就锁死了，谁都不能动！

"""
handler = 处理者 / 处理器
专门负责搞定某一类技术细节，让主代码更干净。
"""
def pdf_loader(filepath: str, passwd=None) -> list[Document]:
    return PyPDFLoader(filepath, passwd).load()


def txt_loader(filepath: str) -> list[Document]:
    return TextLoader(filepath,encoding="utf-8").load()
