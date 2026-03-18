import time
import os

# 1 = Jalan, 0 = Tembok, S = Start, G = Goal
MAZE = [
    ['S', 1, 0, 1, 1, 1, 0, 1, 1, 1],
    [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    [1, 1, 1, 1, 0, 0, 1, 1, 0, 1],
    [1, 0, 0, 0, 1, 1, 1, 0, 0, 1],
    [1, 1, 1, 0, 1, 0, 1, 1, 1, 1],
    [0, 0, 1, 1, 1, 0, 0, 0, 0, 1],
    [1, 1, 1, 0, 0, 1, 1, 1, 1, 1],
    [1, 0, 1, 1, 1, 1, 0, 0, 0, 0],
    [1, 0, 0, 0, 0, 1, 1, 1, 0, 1],
    [1, 1, 1, 1, 1, 1, 0, 1, 1, 'G']
]

N = len(MAZE)
solution = [[' ' for _ in range(N)] for _ in range(N)]

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_maze(curr_x, curr_y, status="Mencari..."):
    clear_screen()
    print("=== Rat in a Maze: Backtracking Visualizer ($10x10$) ===")
    print(f"Status: {status}")
    print("-" * 42)
    for r in range(N):
        print("|", end="")
        for c in range(N):
            if r == curr_x and c == curr_y:
                print(" 🐭", end="") 
            elif MAZE[r][c] == 0:
                print(" ██", end="") 
            elif solution[r][c] == '.':
                print(" 🟢", end="") 
            elif MAZE[r][c] == 'G':
                print(" 🧀", end="") 
            else:
                print("   ", end="")
        print(" |")
    print("-" * 42)
    time.sleep(0.15) 

def is_safe(x, y):
    return 0 <= x < N and 0 <= y < N and (MAZE[x][y] in [1, 'G', 'S']) and solution[x][y] == ' '

def solve_maze(x, y):
    if 0 <= x < N and 0 <= y < N and MAZE[x][y] == 'G':
        solution[x][y] = '.'
        print_maze(x, y, "SOLUSI DITEMUKAN!")
        return True

    if is_safe(x, y):
        solution[x][y] = '.' 
        print_maze(x, y, f"Mencoba koordinat ({x}, {y})")

        for dx, dy in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
            if solve_maze(x + dx, y + dy):
                return True

        solution[x][y] = ' ' 
        print_maze(x, y, f"Buntu di ({x}, {y})! Mundur...")
        return False

    return False

if __name__ == "__main__":
    solve_maze(0, 0)