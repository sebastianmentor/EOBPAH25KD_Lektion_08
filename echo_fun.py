from typing import Generator


def echo_round() -> Generator[int, float, str]:
    sent = yield 0
    while sent >= 0:
        sent = yield round(sent)
    return "Done"


my_gen = echo_round()
print(my_gen)
iter(my_gen)
print(next(my_gen))
while True:
    try:
        user_input = float(input("Enter float!"))
        print(my_gen.send(user_input))

    except ValueError:
        print("Oppsi... must be float -> xx.xxx")

    except StopIteration as e:
        print("Generator stop!")
        print(e)
        break

# print(my_gen.send(3.1415))
# print(my_gen.send(-44.2))
