# Tuple Operations

numbers = (10, 20, 30, 40, 50)

print("Original Tuple:", numbers)
print("First Element:", numbers[0])
print("Last Element:", numbers[-1])
print("Tuple Length:", len(numbers))
print("Maximum Value:", max(numbers))
print("Minimum Value:", min(numbers))
print("Sum of Elements:", sum(numbers))

# Tuple Methods
print("Count of 20:", numbers.count(20))
print("Index of 30:", numbers.index(30))

# Tuple Slicing
print("First Three Elements:", numbers[:3])

# Tuple Iteration
print("Tuple Elements:")
for num in numbers:
    print(num)