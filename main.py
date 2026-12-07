import pygame
import numpy as np
import sys
from logic import update_grid

# 初始化 Pygame
pygame.init()

# --- 基础参数设置 ---
WIDTH, HEIGHT = 800, 600
GRID_SIZE = 20
ROWS = HEIGHT // GRID_SIZE
COLS = WIDTH // GRID_SIZE
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Conway's Game of Life - 期末项目展示")
font = pygame.font.SysFont('simhei', 24) # 使用黑体显示中文

# 颜色定义
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (40, 40, 40)
RED = (255, 0, 0)

def draw_grid(screen, grid, generation, is_running):
    """绘制网格、细胞和状态信息"""
    screen.fill(BLACK)
    # 绘制网格线和细胞
    for r in range(ROWS):
        for c in range(COLS):
            if grid[r, c] == 1:
                pygame.draw.rect(screen, WHITE, (c * GRID_SIZE, r * GRID_SIZE, GRID_SIZE - 1, GRID_SIZE - 1))
            else:
                pygame.draw.rect(screen, GRAY, (c * GRID_SIZE, r * GRID_SIZE, GRID_SIZE - 1, GRID_SIZE - 1), 1)
    
    # 显示提示信息和代数
    status_text = "运行中" if is_running else "已暂停 (按空格继续)"
    text_surface = font.render(f"代数: {generation} | 状态: {status_text} | 鼠标左键绘制细胞", True, RED)
    screen.blit(text_surface, (10, 10))

def main():
    # 初始化一个随机分布的网格 (0为死，1为活)
    # p=[0.8, 0.2] 意味着80%概率为0，20%概率为1
    grid = np.random.choice([0, 1], size=(ROWS, COLS), p=[0.8, 0.2])
    
    clock = pygame.time.Clock()
    is_running = False # 初始暂停，方便展示
    generation = 0     # 记录代数
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
                
            # 交互1：键盘控制暂停/继续
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    is_running = not is_running
                    
            # 交互2：鼠标左键点击添加/删除细胞
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                x, y = pygame.mouse.get_pos()
                col = x // GRID_SIZE
                row = y // GRID_SIZE
                # 取反：活变死，死变活
                grid[row, col] = 1 - grid[row, col]
        
        # 如果处于运行状态，更新网格
        if is_running:
            grid = update_grid(grid)
            generation += 1
            
        # 渲染
        draw_grid(screen, grid, generation, is_running)
        pygame.display.flip()
        
        # 帧率控制：每秒刷新10次（调整这个值可以改变演化速度）
        clock.tick(10)

if __name__ == "__main__":
    main()