# list med tal [...]

my_list:list[int] = []
for i in range(1,101):
    my_list.append(i)

print(my_list)

my_list_v2:list[int] = [i for i in range(1,101)]

print(my_list_v2)
print(f"{my_list==my_list_v2=}")

##############################

# ugly sort
my_list_even = []
for num in my_list:
    if num%2 == 0: 
        my_list_even.append(num)

print(my_list_even)

# better
my_list_even_v2 = [num for num in my_list_v2 if num%2==0]
print(my_list_even_v2)

#############################

sum_odd = 0
for num in my_list:
    if num%2==1:
        sum_odd+=num

print(sum_odd)

print(sum([num for num in my_list if num%2==1]))


###
# my_big_list = [n for n in range(100_000_000)]

# # sum_big_odd = 0
# # for num in my_big_list:
# #     if num%2==1:
# #         sum_big_odd+=num

# # print(sum_big_odd)

# sum_big_odd_generator = (n for n in my_big_list if n%2==1)

# print(sum_big_odd_generator)
# print(sum(sum_big_odd_generator))
# print(sum_big_odd_generator.__next__())


### 

# fizzbuzz = ["fizz"+(k) for n in my_list]

pair_of_dividers = []
for k in my_list:
    for u in my_list:
        if u%k==0:
            pair_of_dividers.append((u,k))


numbers = [(u,k) for k in my_list for u in my_list if u%k==0]
print(numbers)
print(f"{numbers==pair_of_dividers=}")

m = [[i*k for i in range(1,4)] for k in range(1,4)]
print(m)

m_flatt = [element for row in m for element in row]
print(m_flatt)