from collections import defaultdict

def file_to_mat(filename: str) -> list[str]:
    with open(filename) as fp:
        return [line.strip() for line in fp]


def count_squares(lines: list[str]) -> int:
    points = [(i, j) for i, row in enumerate(lines) for j, char in enumerate(row) if char == '#']

    diagonals = defaultdict(list)

    for a in range(len(points)):
        for b in range(a + 1, len(points)):
            x1, y1 = points[a]
            x2, y2 = points[b]

            midpoint = (x1+x2,y1+y2)

            length = (x2 - x1)**2 + (y2-y1)**2

            diagonals[(midpoint, length)].append((points[a], points[b]))
    ans = 0

    for pairs in diagonals.values():
        for i in range(len(pairs)):
            for j in range(i+1, len(pairs)):
                (x1, y1), (x2, y2) = pairs[i]
                (x3, y3), (x4, y4) = pairs[j]

                dot = (x2 - x1) * (x4 - x3) + (y2 - y1) * (y4 - y3)

                if dot == 0:
                    ans += 1

    return ans



mat = file_to_mat("day3/input.txt")
print(count_squares(mat))
