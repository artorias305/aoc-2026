with open("input.txt") as fp:
	tape = fp.read().replace("\n", "")

def shortest_pattern_length(barcode: str) -> int:
	n = len(barcode)

	for L in range(1, n+1):
		pattern = [None] * L
		valid = True

		for i, char in enumerate(barcode):
			if char == '?':
				continue
			if pattern[i % L] is None:
				pattern[i % L] = char
			elif pattern[i % L] != char:
				valid = False
				break
		if valid:
			return L
	return n

print(shortest_pattern_length(tape))