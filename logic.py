import numpy as np

def update_grid(grid):
    """
    核心算法：根据康威生命游戏规则更新网格
    规则：
    1. 活细胞：邻居数<2或>3则死亡（孤单或拥挤）
    2. 死细胞：邻居数=3则复活（繁殖）
    3. 活细胞：邻居数=2或3则存活
    """
    rows, cols = grid.shape
    # 创建一个同样大小的全0新网格，存放下一代
    new_grid = np.zeros((rows, cols), dtype=int)
    
    for r in range(rows):
        for c in range(cols):
            # 获取周围8个邻居的活细胞总数
            # 使用取模运算 (%) 实现“环形边界”，即边缘细胞连接到对侧
            total = 0
            for i in range(-1, 2):
                for j in range(-1, 2):
                    if i == 0 and j == 0:
                        continue
                    neighbor_r = (r + i) % rows
                    neighbor_c = (c + j) % cols
                    total += grid[neighbor_r, neighbor_c]
            
            # 核心规则判定
            if grid[r, c] == 1:  # 当前是活细胞
                if total == 2 or total == 3:
                    new_grid[r, c] = 1 # 存活
            else:                # 当前是死细胞
                if total == 3:
                    new_grid[r, c] = 1 # 复活
    return new_grid