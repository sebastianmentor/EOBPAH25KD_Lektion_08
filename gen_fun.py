from typing import Generator


def my_range(end: int) -> Generator[int, None, None]:
    assert end > 0
    count = 0
    while end > count:
        yield count
        count += 1


for num in range(10):
    print(num)

print("*" * 20)
for num in my_range(10):
    print(num)

# print("*"*20)
# for num in [n for n in range(10_000_000_000)]:
#     print(num)

my_loop = range(100, 201, 2)

for number in my_loop:
    print(number, "->", sep="", end="")
print()

my_loop_2 = my_range(10)
print(my_loop_2)
my_loop_2_iterator = iter(my_loop_2)
print(next(my_loop_2))
# for tal in my_loop_2:
#     print(tal, end="->")

print(next(my_loop_2))
print(next(my_loop_2))
print(next(my_loop_2))
print(next(my_loop_2))
print(next(my_loop_2))
print(next(my_loop_2))
print(next(my_loop_2))
print(next(my_loop_2))
print(next(my_loop_2)) 

# print(next(my_loop_2)) 
for _ in my_loop_2:
    print("Yeeeyy")


def f(a, b, c):
    return a + b + c


def t(x, y, z):
    result = f(x, y, z)
    return result
