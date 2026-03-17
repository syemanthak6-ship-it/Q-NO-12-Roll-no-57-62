


def print_grid(grid):
    for row in grid:
        print(" ".join(row))
    print()


def is_valid(grid, word, row, col, direction):
    n = len(grid)

    if direction == "H":
        if col + len(word) > n:
            return False
        for i in range(len(word)):
            if grid[row][col + i] != '-' and grid[row][col + i] != word[i]:
                return False

    else:  
        if row + len(word) > n:
            return False
        for i in range(len(word)):
            if grid[row + i][col] != '-' and grid[row + i][col] != word[i]:
                return False

    return True


def place_word(grid, word, row, col, direction):
    positions = []
    if direction == "H":
        for i in range(len(word)):
            if grid[row][col + i] == '-':
                grid[row][col + i] = word[i]
                positions.append((row, col + i))
    else:
        for i in range(len(word)):
            if grid[row + i][col] == '-':
                grid[row + i][col] = word[i]
                positions.append((row + i, col))
    return positions


def remove_word(grid, positions):
    for r, c in positions:
        grid[r][c] = '-'


def solve(grid, words, index, steps):
    if index == len(words):
        return True

    word = words[index]
    n = len(grid)

    for i in range(n):
        for j in range(n):
            for d in ["H", "V"]:
                if is_valid(grid, word, i, j, d):
                    steps.append(f"Placed '{word}' at ({i},{j}) {d}")
                    pos = place_word(grid, word, i, j, d)

                    if solve(grid, words, index + 1, steps):
                        return True

                    steps.append(f"Backtracking '{word}'")
                    remove_word(grid, pos)

    return False




grid = [
    ['-', '-', '-', '-', '-'],
    ['-', '-', '-', '-', '-'],
    ['-', '-', '-', '-', '-'],
    ['-', '-', '-', '-', '-'],
    ['-', '-', '-', '-', '-']
]


words = ["HELLO", "WORLD", "LEVEL"]

steps = []

print("Initial Grid:")
print_grid(grid)

if solve(grid, words, 0, steps):
    print("Final Grid:")
    print_grid(grid)
else:
    print("No solution found")


with open("crossword_solver_output.txt", "w") as f:
    f.write("Steps:\n")
    for s in steps:
        f.write(s + "\n")

    f.write("\nFinal Grid:\n")
    for row in grid:
        f.write(" ".join(row) + "\n")

