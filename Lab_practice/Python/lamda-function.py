squeare=lambda x:x*x
print(squeare(3))

add=lambda a,b:a+b
print(add(15,6))

# Practice questions
# Try these yourself:
# 1. Create a lambda function to find the cube of a number.

cube=lambda a:a*a*a
print(cube(10))

# 2. Create a lambda function to find the maximum of two numbers.

max_of_two=lambda a,b: a if a>b else b
print(max_of_two(15,52))

# 3. Create a lambda function to calculate simple interest.
# 4. Use filter() to display even numbers from a list.

numbers = [1, 2, 3, 4, 5, 6]

result = list(filter(lambda x: x % 2 == 0, numbers))

print(result)

# 5. Use map() to calculate the square of each number in a list.

numbers = [1, 2, 3, 4, 5]

result = list(map(lambda x: x * x, numbers))

print(result)