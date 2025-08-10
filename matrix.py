
# Matrix Script Decoder without libraries
# Reads N x M matrix column-wise from top to bottom, left to right
# Keeps alphanumeric chars together
# Replaces any symbols/spaces between them with a single space
# No 'if' statements used


# Read N and M
N, M = map(int, input().split())

# Read the matrix
matrix = [input() for _ in range(N)]

# Read column-wise into one string
decoded = "".join(matrix[row][col] for col in range(M) for row in range(N))

# Convert into list of characters, replacing non-alphanumeric with space
chars = [c if c.isalnum() else " " for c in decoded]

# Join and replace multiple spaces with single space
result = " ".join("".join(chars).split())

# Print result
print(result)