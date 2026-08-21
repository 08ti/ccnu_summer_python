import random
import math
import matplotlib.pyplot as plt


# --- 1. 辅助函数：计算两点间的欧几里得距离 ---
def distance(city1, city2):
    return math.sqrt((city1[0] - city2[0]) ** 2 + (city1[1] - city2[1]) ** 2)


# --- 2. 计算总路径长度 (目标函数) ---
def total_distance(route, cities):
    dist = 0
    for i in range(len(route) - 1):
        dist += distance(cities[route[i]], cities[route[i + 1]])
    dist += distance(cities[route[-1]], cities[route[0]])  # 回到起点
    return dist


# --- 3. 生成邻域解 (交换两个随机城市) ---
def get_neighbor(route):
    new_route = route[:]
    i, j = random.sample(range(len(route)), 2)
    new_route[i], new_route[j] = new_route[j], new_route[i]
    return new_route


# --- 4. 模拟退火主算法 ---
def simulated_annealing_tsp(cities, initial_temp=10000, alpha=0.995,
                            temp_min=1e-3, iterations_per_temp=100):
    num_cities = len(cities)

    # 初始化：随机生成初始路线
    current_route = list(range(num_cities))
    random.shuffle(current_route)

    current_dist = total_distance(current_route, cities)

    best_route = current_route[:]
    best_dist = current_dist

    temp = initial_temp

    history = []  # 记录每次找到的最佳距离，用于观察收敛

    while temp > temp_min:
        for _ in range(iterations_per_temp):
            new_route = get_neighbor(current_route)
            new_dist = total_distance(new_route, cities)

            delta_e = new_dist - current_dist

            # 接受准则
            if delta_e < 0:
                current_route = new_route
                current_dist = new_dist
            else:
                prob = math.exp(-delta_e / temp)
                if random.random() < prob:
                    current_route = new_route
                    current_dist = new_dist

            # 更新全局最佳
            if current_dist < best_dist:
                best_dist = current_dist
                best_route = current_route[:]

        history.append(best_dist)
        temp *= alpha  # 降温

    return best_route, best_dist, history


# --- 5. 示例运行与可视化 ---
if __name__ == "__main__":
    # 生成 50 个随机城市坐标 (0-100 范围内)
    num_cities = 50
    cities = [(random.uniform(0, 100), random.uniform(0, 100)) for _ in range(num_cities)]

    print(f"正在求解 {num_cities} 个城市的 TSP 问题...")
    best_route, best_dist, history = simulated_annealing_tsp(cities)

    print(f"找到的最短路径长度: {best_dist:.2f}")
    print(f"最佳访问顺序: {best_route}")

    # 可视化结果
    plt.figure(figsize=(10, 5))

    # 路径图
    plt.subplot(1, 2, 1)
    route_cities = [cities[i] for i in best_route] + [cities[best_route[0]]]  # 闭合回路
    xs, ys = zip(*route_cities)
    plt.plot(xs, ys, 'o-', markersize=4, linewidth=1)
    plt.scatter([c[0] for c in cities], [c[1] for c in cities], c='red', s=10)
    plt.title(f"最优路径 (总长: {best_dist:.2f})")
    plt.xlabel("X 坐标")
    plt.ylabel("Y 坐标")
    plt.grid(True)

    # 收敛曲线
    plt.subplot(1, 2, 2)
    plt.plot(history)
    plt.title("最佳距离随降温过程的变化")
    plt.xlabel("降温迭代次数")
    plt.ylabel("当前最佳总距离")
    plt.grid(True)

    plt.tight_layout()
    plt.show()