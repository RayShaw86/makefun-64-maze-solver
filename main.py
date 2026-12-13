"""64-Maze Blitz: fast BFS solver for up to 64 mazes.

Reads either /input/<id>.in files (writing /output/<id>.out) or stdin.
Each batch starts with T, then T blocks of: R C followed by R rows using
'#' for walls, 'S' for start and 'E' for exit. Prints the shortest path
length in steps for each maze, or -1 when the exit is unreachable.
"""
import os
import sys


def solve_batch(data):
    toks = data.split()
    if not toks:
        return []
    it = iter(toks)
    total = int(next(it))
    answers = []
    for _ in range(total):
        rows = int(next(it))
        cols = int(next(it))
        grid = b"".join(next(it) for _ in range(rows))
        start = grid.find(83)  # 'S'
        goal = grid.find(69)  # 'E'
        if start < 0 or goal < 0:
            answers.append(-1)
            continue
        seen = bytearray(rows * cols)
        seen[start] = 1
        frontier = [start]
        steps = 0
        answer = -1
        wall = 35  # '#'
        while frontier and answer < 0:
            steps += 1
            nxt = []
            append = nxt.append
            for pos in frontier:
                col = pos % cols
                for nb in (pos - cols, pos + cols,
                           pos - 1 if col else -1,
                           pos + 1 if col != cols - 1 else -1):
                    if 0 <= nb < rows * cols and not seen[nb] and grid[nb] != wall:
                        if nb == goal:
                            answer = steps
                            break
                        seen[nb] = 1
                        append(nb)
                if answer >= 0:
                    break
            frontier = nxt
        answers.append(answer)
    return answers


def main():
    # Judge mode uses /input files; stdin mode keeps local testing simple.
    if os.path.isdir("/input"):
        os.makedirs("/output", exist_ok=True)
        for name in sorted(os.listdir("/input")):
            if name.endswith(".in"):
                with open(os.path.join("/input", name), "rb") as f:
                    answers = solve_batch(f.read())
                with open(os.path.join("/output", name[:-3] + ".out"), "w") as f:
                    f.write("\n".join(map(str, answers)) + "\n")
    else:
        answers = solve_batch(sys.stdin.buffer.read())
        sys.stdout.write("\n".join(map(str, answers)) + ("\n" if answers else ""))


if __name__ == "__main__":
    main()
