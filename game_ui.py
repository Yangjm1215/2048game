# 2048游戏界面模块
# 负责处理游戏的图形界面显示，包括棋盘、数字方块、分数等

import pygame

# 定义颜色常量（使用2048官方配色方案）
COLORS = {
    0: (204, 192, 179),       # 空白格子颜色
    2: (238, 228, 218),       # 数字2的颜色
    4: (237, 224, 200),       # 数字4的颜色
    8: (242, 177, 121),       # 数字8的颜色
    16: (245, 149, 99),       # 数字16的颜色
    32: (246, 124, 95),       # 数字32的颜色
    64: (246, 94, 59),        # 数字64的颜色
    128: (237, 207, 114),     # 数字128的颜色
    256: (237, 204, 97),      # 数字256的颜色
    512: (237, 200, 80),      # 数字512的颜色
    1024: (237, 197, 63),     # 数字1024的颜色
    2048: (237, 194, 46),     # 数字2048的颜色
}

# 数字文字颜色（深色数字用于浅色背景，浅色数字用于深色背景）
TEXT_COLORS = {
    0: (204, 192, 179),       # 空白格子不显示文字
    2: (119, 110, 101),       # 数字2使用深色文字
    4: (119, 110, 101),       # 数字4使用深色文字
    8: (249, 246, 242),       # 数字8及以上使用浅色文字
    16: (249, 246, 242),
    32: (249, 246, 242),
    64: (249, 246, 242),
    128: (249, 246, 242),
    256: (249, 246, 242),
    512: (249, 246, 242),
    1024: (249, 246, 242),
    2048: (249, 246, 242),
}

# 游戏界面常量
GRID_SIZE = 4                  # 棋盘大小（4x4）
CELL_SIZE = 100                # 每个格子的大小（像素）
GAP = 10                       # 格子之间的间距（像素）
PADDING = 40                   # 界面边缘的padding

# 计算窗口大小
WINDOW_WIDTH = PADDING * 2 + CELL_SIZE * GRID_SIZE + GAP * (GRID_SIZE - 1)
WINDOW_HEIGHT = WINDOW_WIDTH + 100  # 额外空间显示分数和按钮

class GameUI:
    def __init__(self):
        """初始化游戏界面"""
        # 初始化Pygame
        pygame.init()
        
        # 创建游戏窗口
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("2048小游戏")
        
        # 设置字体
        self.font_large = pygame.font.Font(None, 60)    # 大字体用于大数字
        self.font_medium = pygame.font.Font(None, 40)   # 中字体用于中等数字
        self.font_small = pygame.font.Font(None, 28)    # 小字体用于小数字
        self.font_button = pygame.font.Font(None, 30)   # 按钮字体
        
        # 初始化分数显示
        self.score = 0
        self.best_score = 0  # 最高分
    
    def draw_background(self):
        """绘制游戏背景"""
        # 整体背景颜色
        self.screen.fill((187, 173, 160))
    
    def draw_grid(self):
        """绘制棋盘网格"""
        for i in range(GRID_SIZE):
            for j in range(GRID_SIZE):
                # 计算每个格子的位置
                x = PADDING + j * (CELL_SIZE + GAP)
                y = PADDING + 80 + i * (CELL_SIZE + GAP)  # 80是顶部信息区域的高度
                
                # 绘制格子背景
                rect = pygame.Rect(x, y, CELL_SIZE, CELL_SIZE)
                pygame.draw.rect(self.screen, (204, 192, 179), rect, border_radius=6)
    
    def draw_tile(self, value, row, col):
        """
        绘制单个数字方块
        :param value: 方块中的数字值
        :param row: 方块所在的行
        :param col: 方块所在的列
        """
        # 计算方块位置
        x = PADDING + col * (CELL_SIZE + GAP)
        y = PADDING + 80 + row * (CELL_SIZE + GAP)
        
        # 获取方块颜色
        color = COLORS.get(value, (60, 58, 50))  # 默认深色用于大于2048的数字
        text_color = TEXT_COLORS.get(value, (249, 246, 242))
        
        # 绘制方块背景
        rect = pygame.Rect(x, y, CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(self.screen, color, rect, border_radius=6)
        
        # 如果数字不为0，绘制数字
        if value != 0:
            # 根据数字大小选择字体
            if value <= 128:
                font = self.font_large
            elif value <= 1024:
                font = self.font_medium
            else:
                font = self.font_small
            
            # 渲染数字文字
            text = font.render(str(value), True, text_color)
            # 获取文字矩形，用于居中显示
            text_rect = text.get_rect(center=(x + CELL_SIZE // 2, y + CELL_SIZE // 2))
            self.screen.blit(text, text_rect)
    
    def draw_board(self, grid):
        """绘制整个棋盘"""
        # 先绘制网格背景
        self.draw_grid()
        
        # 然后绘制每个方块
        for i in range(GRID_SIZE):
            for j in range(GRID_SIZE):
                self.draw_tile(grid[i][j], i, j)
    
    def draw_score(self):
        """绘制分数显示区域"""
        # 绘制标题
        title_text = self.font_large.render("2048", True, (119, 110, 101))
        title_rect = title_text.get_rect(left=PADDING, top=10)
        self.screen.blit(title_text, title_rect)
        
        # 绘制当前分数框
        score_box = pygame.Rect(WINDOW_WIDTH - 200, 10, 160, 50)
        pygame.draw.rect(self.screen, (187, 173, 160), score_box, border_radius=6)
        
        # 分数标签
        score_label = self.font_small.render("分数", True, (238, 228, 218))
        score_label_rect = score_label.get_rect(left=WINDOW_WIDTH - 180, top=15)
        self.screen.blit(score_label, score_label_rect)
        
        # 当前分数值
        score_value = self.font_medium.render(str(self.score), True, (255, 255, 255))
        score_value_rect = score_value.get_rect(right=WINDOW_WIDTH - 25, top=30)
        self.screen.blit(score_value, score_value_rect)
    
    def draw_restart_button(self):
        """绘制重新开始按钮"""
        button_rect = pygame.Rect(WINDOW_WIDTH // 2 - 70, WINDOW_HEIGHT - 60, 140, 40)
        pygame.draw.rect(self.screen, (143, 122, 102), button_rect, border_radius=6)
        
        button_text = self.font_button.render("重新开始", True, (255, 255, 255))
        button_text_rect = button_text.get_rect(center=button_rect.center)
        self.screen.blit(button_text, button_text_rect)
        
        return button_rect
    
    def draw_game_over(self, won):
        """绘制游戏结束/胜利提示"""
        # 创建半透明遮罩
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
        overlay.set_alpha(180)  # 设置透明度
        overlay.fill((0, 0, 0))
        self.screen.blit(overlay, (0, 0))
        
        # 显示提示文字
        if won:
            title = self.font_large.render("恭喜获胜!", True, (255, 215, 0))
        else:
            title = self.font_large.render("游戏结束", True, (255, 255, 255))
        
        title_rect = title.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 30))
        self.screen.blit(title, title_rect)
        
        # 显示分数
        score_text = self.font_medium.render(f"最终分数: {self.score}", True, (255, 255, 255))
        score_rect = score_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 10))
        self.screen.blit(score_text, score_rect)
        
        # 显示重新开始按钮
        restart_button_rect = pygame.Rect(WINDOW_WIDTH // 2 - 80, WINDOW_HEIGHT // 2 + 50, 160, 45)
        pygame.draw.rect(self.screen, (143, 122, 102), restart_button_rect, border_radius=6)
        
        button_text = self.font_button.render("再来一局", True, (255, 255, 255))
        button_text_rect = button_text.get_rect(center=restart_button_rect.center)
        self.screen.blit(button_text, button_text_rect)
        
        return restart_button_rect
    
    def update_score(self, new_score):
        """更新分数"""
        self.score = new_score
        # 更新最高分
        if self.score > self.best_score:
            self.best_score = self.score
    
    def reset_score(self):
        """重置分数（用于重新开始游戏）"""
        self.score = 0
    
    def display(self, grid, game_over=False, won=False):
        """
        显示完整的游戏界面
        :param grid: 当前棋盘状态
        :param game_over: 是否游戏结束
        :param won: 是否获胜
        """
        # 绘制背景
        self.draw_background()
        
        # 绘制分数
        self.draw_score()
        
        # 绘制棋盘
        self.draw_board(grid)
        
        # 绘制重新开始按钮
        button_rect = self.draw_restart_button()
        
        # 如果游戏结束或获胜，显示提示
        if game_over or won:
            button_rect = self.draw_game_over(won)
        
        # 更新显示
        pygame.display.flip()
        
        return button_rect