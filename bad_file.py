from typing import TypeVar, Union, Generic

T = TypeVar("T")
K = TypeVar("K", int, float)
W = TypeVar("W", int, str)
G = Generic()

def square(tal:int|float) -> int:
    return int(tal*tal)

def square_v2(tal:K) -> K:
    return tal*tal

def double(n:int|float|str) -> int|float|str:
    return n*2

def identity(something:T) -> T:
    return something

def put_in_list(something:T) -> list[T]:
    return [something]

def square_fun(value:W) -> W:
    return value*2

def box_list(*args:T) -> list[T]:
    # return list(args)
    return [a for a in args]

def bad_func(value):
    return 2*value

my_string:str = "Min string har kansken annotations?"
my_list:list[str] = ["Hej", "då", "dådå"]

print(square.__annotations__)
# print(my_list.__contains__)
print(__annotations__)

print(square(5))
print(square(5.5))
# print(square("5"))

print(square_v2(5)) 
print(square_v2(5.5))
# print(square_v2("5"))

print(double.__annotations__)
print(double(5))
print(double(5.5))
print(double("5"))
print("5" + "5")

print(identity("Hej"))
print(identity(5))
print(identity(square))

print(put_in_list("Hej"))
print(put_in_list(5))
print(put_in_list(square))

print(square_fun("hej")) # W = str -> str (ok)
print(square_fun(23)) # W = int -> int (not ok since we return a string!!)

my_box_1:list[T] = box_list(1,2,3,4)
my_box_2:list[T] = box_list("1", "2", "3", "4")
my_box_3:list[T] = box_list(1, "2", True, print)

new_value = bad_func("3")
print(new_value)