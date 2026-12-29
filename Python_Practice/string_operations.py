text = "Hello World"

# Reverse a string
reversed_text = text[::-1]

# Count vowels
vowels = "aeiouAEIOU"
vowel_count = sum(1 for char in text if char in vowels)

# Count uppercase and lowercase
uppercase_count = sum(1 for char in text if char.isupper())
lowercase_count = sum(1 for char in text if char.islower())

# Check palindrome
word = "madam"
is_palindrome = word == word[::-1]

print("Original String:", text)
print("Reversed String:", reversed_text)
print("Vowel Count:", vowel_count)
print("Uppercase Count:", uppercase_count)
print("Lowercase Count:", lowercase_count)
print("Is Palindrome:", is_palindrome)