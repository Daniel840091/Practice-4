import math
import random

numbers = [4, 9, 16, 25]

print("Min:", min(numbers))
print("Max:", max(numbers))
print("Absolute:", abs(-10))
print("Round:", round(3.14159, 2))
print("Power:", pow(2, 3))

print("Square root:", math.sqrt(16))
print("Ceil:", math.ceil(3.2))
print("Floor:", math.floor(3.8))
print("Pi:", math.pi)
print("Euler's number:", math.e)

print("Random float:", random.random())
print("Random integer:", random.randint(1, 10))
print("Random choice:", random.choice(numbers))

random.shuffle(numbers)
print("Shuffled list:", numbers)