
def file_to_mat(filename: str) -> list[str]:
    with open(filename) as fp:
        return [line.strip() for line in fp]


def count_squares(lines: list[str]) -> int:
    ans = 0

    n = len(lines)
    m = len(lines[0])

    for size in range(2, min(n, m) + 1):
        for i in range(n - size + 1):
            for j in range(m - size + 1):
                square = [
                    row[j:j + size]
                    for row in lines[i:i + size]
                ]

                if (square[0][0] == '#' and
                    square[-1][0] == '#' and
                    square[0][-1] == '#' and
                    square[-1][-1] == '#'):
                    ans += 1

    return ans


mat = file_to_mat("day3/input.txt")
print(count_squares(mat))
