import numpy as np
import random
import matplotlib.pyplot as plt

# ==========================================
# 1. 数据准备与问题定义 (模拟24B场景)
# ==========================================
# 假设我们有 N 个工件需要在 M 台机器上加工
# processing_times[i][j] 表示第 i 个工件在第 j 台机器上的加工时间
num_jobs = 20      # 工件数量 (对应题目中的烟包或工序数量)
num_machines = 5   # 机器/工序数量

# 随机生成加工时间矩阵 (实际做题时需读取题目附件数据)
np.random.seed(42)
processing_times = np.random.randint(10, 100, size=(num_jobs, num_machines))

# ==========================================
# 2. 核心逻辑：计算最大完工时间 (Makespan)
# ==========================================
def calculate_makespan(sequence, proc_times):
    """
    模拟生产过程，计算给定顺序下的最大完工时间
    sequence: 工件的加工顺序列表，例如 [0, 3, 1, 2...]
    proc_times: 加工时间矩阵
    """
    n_jobs = len(sequence)
    n_machines = proc_times.shape[1]

    # completion_time[i][j] 表示第 i 个被加工的工件在第 j 台机器上的完成时间
    # 初始化一个矩阵来存储完成时间
    completion_time = np.zeros((n_jobs, n_machines))

    for i in range(n_jobs):
        job_idx = sequence[i] # 当前是哪个工件
        for j in range(n_machines):
            if i == 0 and j == 0:
                # 第一个工件在第一台机器
                completion_time[i][j] = proc_times[job_idx][j]
            elif i == 0:
                # 第一行（第一个工件）：只能等前一台机器做完
                completion_time[i][j] = completion_time[i][j-1] + proc_times[job_idx][j]
            elif j == 0:
                # 第一列（第一台机器）：只能等上一个工件做完
                completion_time[i][j] = completion_time[i-1][j] + proc_times[job_idx][j]
            else:
                # 中间情况：必须等“上一个工件在这台机器做完” AND “这个工件在上台机器做完”
                completion_time[i][j] = max(completion_time[i-1][j], completion_time[i][j-1]) + proc_times[job_idx][j]

    # 最大完工时间是最后一个工件在最后一台机器的完成时间
    return completion_time[-1][-1]

# ==========================================
# 3. 模拟退火算法主体
# ==========================================
def simulated_annealing_tsp_like(initial_temp=1000, cooling_rate=0.995, min_temp=1e-3):
    # 初始解：随机生成一个加工顺序 [0, 1, 2, ..., 19] 并打乱
    current_sequence = list(range(num_jobs))
    random.shuffle(current_sequence)

    # 计算初始能量 (Makespan)
    current_cost = calculate_makespan(current_sequence, processing_times)

    # 记录历史最优
    best_sequence = current_sequence[:]
    best_cost = current_cost

    temp = initial_temp
    cost_history = []

    print(f"开始模拟退火... 初始 Makespan: {current_cost}")

    while temp > min_temp:
        # --- 产生新解 (邻域操作) ---
        # 策略：随机交换两个工件的位置 (Swap)
        new_sequence = current_sequence[:]
        i, j = random.sample(range(num_jobs), 2)
        new_sequence[i], new_sequence[j] = new_sequence[j], new_sequence[i]

        # --- 计算新能量 ---
        new_cost = calculate_makespan(new_sequence, processing_times)

        # --- Metropolis 准则 ---
        delta_e = new_cost - current_cost

        # 如果新解更好 (时间更短)，或者以一定概率接受差解
        if delta_e < 0 or random.random() < np.exp(-delta_e / temp):
            current_sequence = new_sequence
            current_cost = new_cost

            # 更新全局最优
            if current_cost < best_cost:
                best_cost = current_cost
                best_sequence = current_sequence[:]

        # --- 降温 ---
        temp *= cooling_rate
        cost_history.append(best_cost)

    return best_sequence, best_cost, cost_history

# ==========================================
# 4. 运行与结果展示
# ==========================================
best_seq, best_mk, history = simulated_annealing_tsp_like()

print("-" * 30)
print(f"优化结束！")
print(f"最优加工顺序: {best_seq}")
print(f"最小最大完工时间 (Makespan): {best_mk}")

# 简单的可视化
plt.figure(figsize=(10, 6))
plt.plot(history)
plt.title("Simulated Annealing Optimization Process (24B Style)")
plt.xlabel("Iteration")
plt.ylabel("Best Makespan")
plt.grid(True)
plt.show()