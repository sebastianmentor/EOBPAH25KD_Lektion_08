import random

def base_account():
    return {"saldo":0,
            "Transactions":[random.randint(1, 100) for _ in range(10)]}


accounts = {acc_num:base_account() for acc_num in range(1_000_000, 1_000_100)}

print(accounts)

my_set = {k for k in range(1000) if k%3==0} 
print(my_set)

my_set_triplet = {(z,y,x) for z in range(10) for x in range(10) for y in range(10)}
print(len(my_set_triplet))
print(my_set_triplet)

###
s_t = []
for acc_num, acc in accounts.items():
    if 42 in acc["Transactions"]:
        s_t.append(acc_num)

special_transactions = [acc_num for acc_num, acc in accounts.items() if 42 in acc["Transactions"]]
print(special_transactions, end="\n\n")

special_acc = {acc_num:acc for acc_num,acc in accounts.items() if 42 in acc["Transactions"]}
print(special_acc)