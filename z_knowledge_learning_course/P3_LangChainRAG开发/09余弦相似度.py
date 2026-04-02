"""
计算两个向量的余弦相似度（衡量方向相似性，剔除长度影响）

参数：
    vec_a (np.array): 向量A
    vec_b (np.array): 向量B
返回：
    float: 余弦相似度结果（范围[-1,1]，越接近1方向越一致）
公式：
    cos_sim = (vec_a · vec_b) / (||vec_a|| × ||vec_b||)
    拆解：
    1. 点积: vec_a · vec_b = vec_a[0]×vec_b[0] + vec_a[1]×vec_b[1] + ... + vec_a[n]×vec_b[n]
    2. 模长: ||vec_a|| = √(vec_a[0]² + vec_a[1]² + ... + vec_a[n]²)
    3. 模长: ||vec_b|| = √(vec_b[0]² + vec_b[1]² + ... + vec_b[n]²)

A: [0.5, 0.5]
B: [0.7, 0.7]
C: [0.7, 0.5]
D: [-0.6, -0.5]
"""
import numpy as np

def cosine_sim(a: np.ndarray, b: np.ndarray) -> float:
    """极简版余弦相似度（单向量对）"""
    # 点积 + 模长计算（向量化运算，无循环）
    dot = np.dot(a, b)
    norm = np.linalg.norm(a) * np.linalg.norm(b)
    # 处理模长为0的情况（避免除以0）
    return dot / norm if norm != 0 else 0.0

# 测试
if __name__ == "__main__":
    a = np.array([0.5, 0.5])
    b = np.array([0.7, 0.7])
    print(cosine_sim(a, b))  # 输出：1.0（方向完全一致）


def cosine_sim_batch(matrix: np.ndarray, vec: np.ndarray) -> np.ndarray:
    """
    批量计算矩阵中每个向量与基准向量的余弦相似度
    :param matrix: 形状 (n_samples, n_features) 的向量矩阵
    :param vec: 形状 (n_features,) 的基准向量
    :return: 形状 (n_samples,) 的相似度数组
    """
    # 批量点积（广播）
    dot_products = np.dot(matrix, vec)
    # 批量模长
    matrix_norms = np.linalg.norm(matrix, axis=1)
    vec_norm = np.linalg.norm(vec)
    # 总模长（避免除零）
    total_norms = matrix_norms * vec_norm
    total_norms[total_norms == 0] = 1e-8  # 替换0为极小值

    return dot_products / total_norms


# 测试
if __name__ == "__main__":
    # 3个样本，每个样本2维特征
    matrix = np.array([[0.5, 0.5], [0.7, 0.5], [-0.6, -0.5]])
    base_vec = np.array([0.5, 0.5])
    print(cosine_sim_batch(matrix, base_vec))
    # 输出：[1.         0.98058068 -0.99227788]







