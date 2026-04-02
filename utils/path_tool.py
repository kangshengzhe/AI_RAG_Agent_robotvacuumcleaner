import os


def get_project_root() -> str:      # 找到项目的最顶层文件夹（根目录）
    """
    获取工程所在的根目录
    :return: 字符串根目录
    """
    # 当前文件的绝对路径
    current_file = os.path.abspath(__file__)
    # 获取工程的根目录, 先获取文件所在的文件夹路径
    current_dir = os.path.dirname(current_file)
    # 获取工程根目录
    project_root = os.path.dirname(current_dir)

    return project_root


def get_abs_path(relative_path: str) -> str:
    """
    传递相对路径, 得到绝对路径
    :param relative_path: 相对路径
    :return: 绝对路径
    """
    project_root = get_project_root()
    return os.path.join(project_root, relative_path)


# ======================
# 测试：打印路径，一看就懂
# ======================
if __name__ == '__main__':
    # 1. 当前文件的绝对路径
    current_file = os.path.abspath(__file__)
    print("1️⃣ 当前文件 path_tool.py 的路径current_file：")
    print(current_file, "\n")

    # 2. 当前文件所在的文件夹（utils 文件夹）
    current_dir = os.path.dirname(current_file)
    print("2️⃣ 当前文件所在文件夹（utils）current_dir：")
    print(current_dir, "\n")

    # 3. 项目根目录
    project_root = os.path.dirname(current_dir)
    print("3️⃣ 最终找到的【项目根目录】project_root：")
    print(project_root, "\n")

# 测试 get_abs_path 到底怎么拼接路径
if __name__ == '__main__':
    # 测试1：读取 agent.yml
    path1 = get_abs_path("config/agent.yml")
    print("✅ 相对路径：config/agent.yml")
    print("✅ 拼接后绝对路径：", path1, "\n")
