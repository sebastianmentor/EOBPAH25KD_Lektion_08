from typing import Protocol

class CompareLT(Protocol):
    def __lt__(self, other):...

class A:
    def __init__(self, word:str):
        self.word = word
        self.lenght = len(word)
    
    def __lt__(self, other:"A") -> bool:
        if not isinstance(other, A): raise TypeError("Incompatible type you dum as!")
        return self.lenght < other.lenght

def compare_two_values(a:CompareLT, b:CompareLT) -> bool:
    return a<b

a1 = A("Hejsan")
a2 = A("Svejsan")

print(compare_two_values(4, 4))
print(compare_two_values(a1, a1))
print(compare_two_values(a1, a2))


class Singer(Protocol):
    def sing(self) -> None:
        ...


class Bird:
    def __init__(self, song:str):
        self.song = song
    
    def sing(self) -> None:
        print(self.song)


class Artist:
    def __init__(self,name:str, text:str):
        self.name = name
        self.text = text

    def sing(self) -> None:
        print(f"Singin lyrix: {self.text}")
    

class Toy:
    def __init__(self, bit_song:str):
        self.bit_song = bit_song

    def sing(self) -> None:
        print(self.bit_song)
        # return self.bit_song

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
    Bird("Kraakraa"),
    Toy("BipbipBIPPBOOP")
]

# list_of_singers:list[Singer] = [
#     Bird("kvitter"),
#     Bird("pipip"),
#     Artist("Sebastian", "Python roule"),
#     Artist("Kalle Anka", "Spring till ankeborg!!"),
#     Bird("Kraakraa"),
#     Car("Volvo"),
#     Toy("BipbipBIPPBOOP"),
#     Car("Saab")
# ]
make_sing(list_of_singers)