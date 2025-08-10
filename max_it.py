# Program: Find the maximum value of (sum of squares of chosen numbers) % M
# We choose exactly one number from each list and test all possible combinations.

K, M = map(int, input().split())  # Read K and M as integers from first line

lists = []                        # This will hold all the lists
for _ in range(K):
    data = list(map(int, input().split()))  # Convert all inputs on the line to integers
    lists.append(data[1:])                  # Ignore the first number (count), store only elements

max_value = 0  # Stores the best (largest) value of S found

def search(index, total):
    global max_value
    if index == K:                 # If we've picked from all lists
        max_value = max(max_value, total % M)  # Update max if better
        return
    for num in lists[index]:       # Try each number in the current list
        search(index + 1, total + num * num)  # Add its square and go to next list

search(0, 0)   # Start from the first list with total = 0
print(max_value)
