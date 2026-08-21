import numpy as np
import matplotlib.pyplot as plt
import random
import math


# ==========================================
# 1. 物理模型与数据准备 (对应问题1)
# ==========================================

def load_data(file_path=None):
    """
    加载光谱数据。
    此处用模拟数据代替，实际使用时请用 pandas 读取 Excel 文件。
    返回: 波数数组(sigma), 反射率数组(R_measured)
    """
    if file_path:
        # import pandas as pd
        # data = pd.read_excel(file_path)
        # sigma = data.iloc[:, 0].values
        # R_measured = data.iloc[:, 1].values / 100.0 # 假设数据是百分比，转为小数
        pass
    else:
        # --- 模拟数据开始 ---
        # 假设真实厚度是 10.5 微米，我们生成带噪声的数据来模拟实测值
        true_thickness = 10.5
        sigma = np.linspace(1000, 4000, 500)  # 波数范围 cm-1
        R_measured = theoretical_reflectance(sigma, true_thickness) + np.random.normal(0, 0.01, len(sigma))
        R_measured = np.clip(R_measured, 0, 1)  # 反射率限制在0-1之间
        # --- 模拟数据结束 ---
        return sigma, R_measured


def get_refractive_index(sigma):
    """
    获取折射率 n。
    题目提到 n 与波长(或波数)有关，这里使用一个简化的柯西色散公式作为示例。
    实际比赛中需要根据文献或题目信息确定更精确的公式。
    sigma: 波数 (cm-1)
    """
    wavelength_um = 10000 / sigma  # 波数转波长 (um)
    # 简化的柯西公式 n = A + B/λ^2，A, B为材料常数
    A, B = 2.6, 0.0  # 碳化硅的近似值，需根据实际情况调整
    n = A + B / (wavelength_um ** 2)
    return n


def theoretical_reflectance(sigma, d, theta_deg=10):
    """
    问题1的数学模型：计算双光束干涉的理论反射率。
    sigma: 波数数组 (cm-1)
    d: 外延层厚度 (um)
    theta_deg: 入射角 (度)
    """
    n = get_refractive_index(sigma)
    theta_rad = np.radians(theta_deg)

    # 根据斯涅尔定律计算折射角
    # n_air * sin(theta_i) = n_film * sin(theta_t)
    # 假设空气折射率为1
    sin_theta_t = np.sin(theta_rad) / n
    # 防止数值错误导致 sin > 1
    sin_theta_t = np.clip(sin_theta_t, -1, 1)
    cos_theta_t = np.sqrt(1 - sin_theta_t ** 2)

    # 光程差 OPD = 2 * n * d * cos(theta_t)
    # 注意单位统一：d(um), sigma(cm-1) -> 需转换
    # OPD(um) = 2 * n * d * cos(theta_t)
    # 相位差 delta = 2 * pi * OPD / wavelength = 2 * pi * OPD(um) * sigma(cm-1) / 10000
    delta = 2 * np.pi * (2 * n * d * cos_theta_t) * sigma / 10000.0

    # 双光束干涉反射率公式 R = R1 + R2 + 2*sqrt(R1*R2)*cos(delta)
    # 为简化，假设表面反射率 R1 和界面反射率 R2 为常数或使用菲涅尔公式计算
    # 这里使用一个简化的干涉公式 R = R_avg * (1 + V * cos(delta))
    # R_avg 是平均反射率，V 是条纹可见度
    R_avg = 0.15  # 示例值
    V = 0.8  # 示例值
    R = R_avg * (1 + V * np.cos(delta))

    return R


# ==========================================
# 2. 模拟退火算法进行参数反演 (对应问题2)
# ==========================================

def calculate_error(d, sigma, R_measured, theta_deg):
    """
    目标函数：计算理论曲线与实测数据的均方误差 (MSE)。
    这个误差就是模拟退火中的“能量”。
    """
    R_theoretical = theoretical_reflectance(sigma, d, theta_deg)
    # 只取两者重叠的部分进行比较
    min_len = min(len(R_theoretical), len(R_measured))
    mse = np.mean((R_theoretical[:min_len] - R_measured[:min_len]) ** 2)
    return mse


def simulated_annealing_inversion(sigma, R_measured, theta_deg=10):
    """
    使用模拟退火算法寻找最佳厚度 d。
    """
    # 初始解：随机猜测一个厚度 (例如在 1 到 20 um 之间)
    current_d = random.uniform(1.0, 20.0)
    current_error = calculate_error(current_d, sigma, R_measured, theta_deg)

    best_d = current_d
    best_error = current_error

    # SA 参数
    T = 1.0  # 初始温度 (误差的量级)
    T_min = 1e-6  # 终止温度
    alpha = 0.95  # 降温系数
    iter_per_T = 50  # 每个温度下的迭代次数

    error_history = []

    print(f"开始反演... 初始厚度: {current_d:.4f} um, 初始误差: {current_error:.6f}")

    while T > T_min:
        for _ in range(iter_per_T):
            # 产生新解：在当前厚度附近随机扰动
            # 扰动幅度随温度降低而减小，实现从粗搜到精搜
            new_d = current_d + random.uniform(-1, 1) * T * 10
            # 保证厚度为正
            new_d = max(0.1, new_d)

            new_error = calculate_error(new_d, sigma, R_measured, theta_deg)

            delta_e = new_error - current_error

            # Metropolis 准则
            if delta_e < 0 or random.random() < math.exp(-delta_e / T):
                current_d = new_d
                current_error = new_error

                if current_error < best_error:
                    best_error = current_error
                    best_d = current_d

        error_history.append(best_error)
        T *= alpha

    return best_d, best_error, error_history


# ==========================================
# 3. 主程序与结果展示
# ==========================================

if __name__ == "__main__":
    # 1. 加载数据 (这里使用模拟数据)
    sigma_data, R_data = load_data()
    incident_angle = 10  # 入射角

    # 2. 运行模拟退火进行反演
    optimal_d, final_error, history = simulated_annealing_inversion(sigma_data, R_data, incident_angle)

    print("-" * 30)
    print(f"反演完成！")
    print(f"计算出的外延层厚度: {optimal_d:.4f} um")
    print(f"最终均方误差: {final_error:.6f}")

    # 3. 结果可视化
    R_fitted = theoretical_reflectance(sigma_data, optimal_d, incident_angle)

    plt.figure(figsize=(12, 5))

    # 光谱拟合图
    plt.subplot(1, 2, 1)
    plt.plot(sigma_data, R_data, label='实测数据', alpha=0.6)
    plt.plot(sigma_data, R_fitted, label=f'理论拟合 (d={optimal_d:.2f}um)', linewidth=2)
    plt.xlabel('波数 (cm-1)')
    plt.ylabel('反射率')
    plt.title('实测光谱与理论模型拟合')
    plt.legend()
    plt.grid(True)

    # 收敛曲线
    plt.subplot(1, 2, 2)
    plt.plot(history)
    plt.xlabel('迭代次数')
    plt.ylabel('最佳均方误差')
    plt.title('模拟退火优化过程')
    plt.grid(True)

    plt.tight_layout()
    plt.show()