# Iterator example
my_list = [1, 2, 3, 4]
my_iter = iter(my_list)

print("Iterator example:")
print(next(my_iter))
print(next(my_iter))

# Custom Iterator
class MyNumbers:
    def __iter__(self):
        self.a = 1
        return self

    def __next__(self):
        if self.a <= 5:
            x = self.a
            self.a += 1
            return x
        else:
            raise StopIteration

print("\nCustom Iterator:")
for num in MyNumbers():
    print(num)

# Generator function
def my_generator():
    for i in range(5):
        yield i

print("\nGenerator function:")
for value in my_generator():
    print(value)

# Generator expression
print("\nGenerator expression:")
gen_exp = (x * 2 for x in range(5))
for value in gen_exp:
    print(value)