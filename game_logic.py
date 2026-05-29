# 2048游戏核心逻辑模块
# 负责处理游戏的核心操作：移动、合并、计分、胜负判断等

import random

def create_empty_grid():
    """
    创建一个空的4x4棋盘
    返回一个二维列表，初始值都为0
    """
    return [[0 for _ in range(4)] for _ in range(4)]

def add_random_tile(grid):
    """
    在棋盘的空白位置随机添加一个新数字
    90%概率生成2，10%概率生成4
    """
    # 收集所有空白位置（值为0的格子）
    empty_cells = []
    for i in range(4):
        for j in range(4):
            if grid[i][j] == 0:
                empty_cells.append((i, j))
    
    # 如果还有空白位置，随机选择一个添加数字
    if empty_cells:
        row, col = random.choice(empty_cells)
        # 90%概率生成2，10%概率生成4
        grid[row][col] = 2 if random.random() < 0.9 else 4

def get_empty_cells(grid):
    """
    获取所有空白格子的位置
    返回一个包含坐标元组的列表
    """
    empty = []
    for i in range(4):
        for j in range(4):
            if grid[i][j] == 0:
                empty.append((i, j))
    return empty

def remove_zeros(line):
    """
    移除一行/列中的所有0
    例如：[2, 0, 2, 0] -> [2, 2]
    """
    return [num for num in line if num != 0]

def merge_line(line):
    """
    合并一行/列中的相邻相同数字
    例如：[2, 2, 4, 4] -> [4, 8]，返回合并后的分数
    """
    score = 0
    merged = []
    i = 0
    while i < len(line):
        # 如果当前数字和下一个数字相同，合并它们
        if i + 1 < len(line) and line[i] == line[i + 1]:
            merged_num = line[i] * 2
            merged.append(merged_num)
            score += merged_num  # 累加分数
            i += 2  # 跳过下一个已合并的数字
        else:
            merged.append(line[i])
            i += 1
    return merged, score

def pad_line(line):
    """
    在一行/列末尾填充0，使其长度为4
    例如：[4, 8] -> [4, 8, 0, 0]
    """
    while len(line) < 4:
        line.append(0)
    return line

def move_left(grid):
    """
    将棋盘所有数字向左移动
    返回移动后的棋盘和本次移动获得的分数
    """
    total_score = 0
    new_grid = create_empty_grid()
    
    for i in range(4):
        # 获取当前行，移除0，合并相同数字，填充0
        line = remove_zeros(grid[i])
        line, score = merge_line(line)
        line = pad_line(line)
        new_grid[i] = line
        total_score += score
    
    return new_grid, total_score

def move_right(grid):
    """
    将棋盘所有数字向右移动
    返回移动后的棋盘和本次移动获得的分数
    """
    total_score = 0
    new_grid = create_empty_grid()
    
    for i in range(4):
        # 获取当前行，反转后向左移动，再反转回来
        line = remove_zeros(grid[i])
        line.reverse()  # 反转
        line, score = merge_line(line)
        line = pad_line(line)
        line.reverse()  # 反转回来
        new_grid[i] = line
        total_score += score
    
    return new_grid, total_score

def move_up(grid):
    """
    将棋盘所有数字向上移动
    返回移动后的棋盘和本次移动获得的分数
    """
    total_score = 0
    new_grid = create_empty_grid()
    
    for j in range(4):
        # 获取当前列（将列转换为行处理）
        line = [grid[i][j] for i in range(4)]
        line = remove_zeros(line)
        line, score = merge_line(line)
        line = pad_line(line)
        # 将处理后的行转换回列
        for i in range(4):
            new_grid[i][j] = line[i]
        total_score += score
    
    return new_grid, total_score

def move_down(grid):
    """
    将棋盘所有数字向下移动
    返回移动后的棋盘和本次移动获得的分数
    """
    total_score = 0
    new_grid = create_empty_grid()
    
    for j in range(4):
        # 获取当前列，反转后向上移动，再反转回来
        line = [grid[i][j] for i in range(4)]
        line.reverse()  # 反转
        line = remove_zeros(line)
        line, score = merge_line(line)
        line = pad_line(line)
        line.reverse()  # 反转回来
        # 将处理后的行转换回列
        for i in range(4):
            new_grid[i][j] = line[i]
        total_score += score
    
    return new_grid, total_score

def grids_equal(grid1, grid2):
    """
    判断两个棋盘是否相同
    如果相同说明没有发生有效的移动
    """
    for i in range(4):
        for j in range(4):
            if grid1[i][j] != grid2[i][j]:
                return False
    return True

def check_win(grid):
    """
    检查是否达到2048（游戏胜利）
    如果任何格子的值为2048，返回True
    """
    for i in range(4):
        for j in range(4):
            if grid[i][j] == 2048:
                return True
    return False

def can_move(grid):
    """
    检查棋盘上是否还有可能的移动
    如果没有可能的移动且没有空白格子，游戏失败
    """
    # 检查是否有空白格子
    for i in range(4):
        for j in range(4):
            if grid[i][j] == 0:
                return True
    
    # 检查水平方向是否有相邻相同的数字
    for i in range(4):
        for j in range(3):
            if grid[i][j] == grid[i][j + 1]:
                return True
    
    # 检查垂直方向是否有相邻相同的数字
    for i in range(3):
        for j in range(4):
            if grid[i][j] == grid[i + 1][j]:
                return True
    
    # 没有任何可能的移动
    return False