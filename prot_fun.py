from typing import Protocol

class CompareLT(Protocol):
    def __lt__(self, other):...

class A:
    ...

def compare_two_values(a:CompareLT, b:CompareLT) -> bool:
    return a<b

a1 = A()
a2 = A()

# print(compare_two_values(4, 4))
# print(compare_two_values(a1, a1))
# print(compare_two_values(a1, a2))


class Singer(Protocol):
    def sing(self):...


class Bird:
    def __init__(self, song:str):
        self.song = song
    
    def sing(self):
        print(self.song)


class Artist:
    def __init__(self,name:str, text:str):
        self.name = name
        self.text = text

    def sing(self):
        print(f"Singin lyrix: {self.text}")
    

class Car:
    def __init__(self, model):
        self.model = model

    def start(self):
        print("Vroom vroom")

def make_sing(singers:list[Singer]):
    for singer in singers:
        singer.sing()


list_of_singers:list[Singer] = [
    Bird("kvitter"),
    Bird("pipip"),
    Artist("Sebastian", "Python roule"),
    Artist("Kalle Anka", "Spring till ankeborg!!"),
    Bird("Kraakraa")
]

# bad_list_of_singers:list[Singer] = [
#     Bird("kvitter"),
#     Bird("pipip"),
#     Artist("Sebastian", "Python roule"),
#     Artist("Kalle Anka", "Spring till ankeborg!!"),
#     Bird("Kraakraa"),
#     Car("Volvo")
# ]

make_sing(list_of_singers)