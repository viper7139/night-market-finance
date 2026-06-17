"""
海滩分鱼问题
规则：N只小猫分鱼，每次将当前鱼数分成N份，多出i条扔掉，取走1份
求初始最少鱼数
"""

def find_min_fish(N, i):
    """从最后一只小猫倒推，找到最小初始鱼数"""
    a_N = 1  # 最后一只小猫取走的鱼数，从1开始递增
    
    while True:
        a = a_N  # 当前小猫的取走份数
        
        # 从第N只到第1只，逆推N-1步
        valid = True
        for _ in range(N - 1):
            numerator = N * a + i          # N * a_k + i
            if numerator % (N - 1) != 0:   # 必须能被N-1整除
                valid = False
                break
            a = numerator // (N - 1)        # 得到 a_{k-1}
        
        if not valid:
            a_N += 1
            continue
        
        # a 现在是 a_1，计算初始鱼数
        return N * a + i


def main():
    N = int(input())
    i = int(input())
    
    result = find_min_fish(N, i)
    print(result)


if __name__ == "__main__":
    main()
