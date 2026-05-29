# 2048小游戏主程序
# 整合游戏逻辑和界面模块，处理用户输入和游戏循环

import pygame
from game_logic import (
    create_empty_grid,
    add_random_tile,
    move_left,
    move_right,
    move_up,
    move_down,
    grids_equal,
    check_win,
    can_move
)
from game_ui import GameUI

def main():
    """游戏主函数"""
    # 创建游戏界面对象
    ui = GameUI()
    
    # 初始化游戏状态
    grid = create_empty_grid()  # 创建空棋盘
    add_random_tile(grid)       # 添加第一个随机数字
    add_random_tile(grid)       # 添加第二个随机数字
    
    game_over = False           # 游戏是否结束
    won = False                 # 是否达到2048
    
    # 游戏主循环
    running = True
    while running:
        # 显示游戏界面，获取重新开始按钮的矩形区域
        button_rect = ui.display(grid, game_over, won)
        
        # 处理事件
        for event in pygame.event.get():
            # 退出游戏事件
            if event.type == pygame.QUIT:
                running = False
            
            # 键盘按键事件（游戏未结束时响应）
            if event.type == pygame.KEYDOWN and not game_over:
                # 保存当前棋盘状态（用于判断是否发生有效移动）
                old_grid = [row[:] for row in grid]
                
                # 根据按键方向移动
                if event.key == pygame.K_LEFT:
                    grid, score = move_left(grid)
                elif event.key == pygame.K_RIGHT:
                    grid, score = move_right(grid)
                elif event.key == pygame.K_UP:
                    grid, score = move_up(grid)
                elif event.key == pygame.K_DOWN:
                    grid, score = move_down(grid)
                
                # 如果棋盘发生了变化（有效移动）
                if not grids_equal(old_grid, grid):
                    # 更新分数
                    ui.update_score(ui.score + score)
                    
                    # 添加新的随机数字
                    add_random_tile(grid)
                    
                    # 检查是否达到2048
                    if check_win(grid) and not won:
                        won = True
                    
                    # 检查是否无法移动（游戏结束）
                    if not can_move(grid):
                        game_over = True
            
            # 鼠标点击事件（处理重新开始按钮）
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                # 判断是否点击了重新开始按钮
                if button_rect.collidepoint(mouse_pos):
                    # 重置游戏状态
                    grid = create_empty_grid()
                    add_random_tile(grid)
                    add_random_tile(grid)
                    ui.reset_score()
                    game_over = False
                    won = False
    
    # 退出Pygame
    pygame.quit()

# 程序入口
if __name__ == "__main__":
    main()