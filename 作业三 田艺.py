# 定义父类：计算机 (Computer)
class Computer:
    def __init__(self, brand, cpu, memory):
        self.brand = brand      # 品牌
        self.cpu = cpu          # CPU型号
        self.memory = memory    # 内存大小
        self.is_on = False      # 电源状态，默认为关

    # 通用方法：开机
    def turn_on(self):
        self.is_on = True
        print(f"--- {self.brand} 计算机正在启动... ---")
        print(f"系统加载完成，CPU: {self.cpu}, 内存: {self.memory}")

    # 通用方法：显示信息
    def show_info(self):
        status = "开机" if self.is_on else "关机"
        print(f"[{self.brand}] 状态: {status} | 配置: {self.cpu} + {self.memory}")


# 定义子类：笔记本电脑 (Laptop)，继承自 Computer
class Laptop(Computer):
    def __init__(self, brand, cpu, memory, battery_capacity):
        # 调用父类的构造函数，初始化通用属性
        super().__init__(brand, cpu, memory)
        self.battery_capacity = battery_capacity  # 特有属性：电池容量

    # 特有方法：检查电池
    def check_battery(self):
        print(f"当前笔记本电池容量为: {self.battery_capacity}mAh，电量充足。")


# 定义子类：游戏台式机 (GamingDesktop)，继承自 Computer
class GamingDesktop(Computer):
    def __init__(self, brand, cpu, memory, gpu):
        # 调用父类的构造函数
        super().__init__(brand, cpu, memory)
        self.gpu = gpu  # 特有属性：独立显卡

    # 重写父类方法：开机时增加显卡自检
    def turn_on(self):
        print(f"--- {self.brand} 游戏主机正在启动... ---")
        print(f"正在检测高性能显卡: {self.gpu} ... 检测通过！")
        self.is_on = True
        print("系统已进入高性能模式。")


# --- 主程序运行部分 ---
if __name__ == "__main__":
    print("=== 创建对象并测试 ===\n")

    # 1. 创建一个笔记本电脑对象
    my_laptop = Laptop("Apple", "M2 Pro", "16GB", "5000")
    my_laptop.turn_on()       # 调用继承自父类的方法
    my_laptop.check_battery() # 调用子类特有的方法
    print("-" * 30)

    # 2. 创建一个台式机对象
    my_pc = GamingDesktop("Alienware", "i9-13900K", "64GB", "RTX 4090")
    my_pc.turn_on()           # 调用重写后的方法（体现多态性）