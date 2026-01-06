# filter() is a built-in Python function that acts like a sieve, letting you keep only the items you want from a collection, based on a condition.



iterable = [1, 2, 3, 4, 5, 6]
filter(function, iterable)


# function: The test that returns true or false
# iterable: The list, tuple, or collection to filter


# For each item in the iterable,
# filter() runs the function,
# Keeps the item if the function returns True
# Skips it if false.






# a simple function that checks if numbers are even:
def is_even(n):
    return n % 2 == 0

numbers = [1, 2, 3, 4, 5, 6]
filtered_numbers = filter(is_even, numbers)
print(list(filtered_numbers))  
# Output: [2, 4, 6]






# filter(None, iterable) filters out falsy values like None, 0, empty strings.

# example:

data = ["", "hello", None, "world", 0, 42]
filtered_data = filter(None, data)
print(list(filtered_data))  # ['hello', 'world', 42]




# Example of using filter

# Filter out negative numbers

numbers = [10, -5, 3, -1, 0, 7]

filtered = filter(lambda x: x >= 0, numbers)

print(list(filtered))  # [10, 3, 0, 7]








# filter numers grester than 10

numbers = [5, 12, 7, 18, 3]

def greater_than_10(n):
    return n > 10

filtered = filter(greater_than_10, numbers)

print(list(filtered))  # [12, 18]






# Filter prime numbers from a list

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

numbers = list(range(20))
filtered = filter(is_prime, numbers)


# filter numbers starting with a

words = ["apple", "banana", "avocado", "cherry"]

def starts_with_a(word):
    return word.startswith('a')

filtered = filter(starts_with_a, words)

print(list(filtered))  # ['apple', 'avocado']
