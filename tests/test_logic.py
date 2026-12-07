import numpy as np
import sys
import os

# 将上级目录加入路径，以便导入 logic.py
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from logic import update_grid

def test_update_grid():
    # 测试场景1：创建一个“闪烁器”（Blinker），这是一种周期性图案
    # 初始状态：竖向三个活细胞 (0, 1, 2)
    grid = np.array([
        [0, 0, 0, 0, 0],
        [0, 0, 1, 0, 0],
        [0, 0, 1, 0, 0],
        [0, 0, 1, 0, 0],
        [0, 0, 0, 0, 0]
    ])
    
    # 经过一代后，应该变成横向三个活细胞
    expected = np.array([
        [0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0],
        [0, 1, 1, 1, 0],
        [0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0]
    ])
    
    result = update_grid(grid)
    
    # 断言结果是否与预期相符
    assert np.array_equal(result, expected), f"测试失败！\n预期:\n{expected}\n实际:\n{result}"
    print("✅ 测试通过：闪烁器演化逻辑正确！")

if __name__ == "__main__":
    test_update_grid()