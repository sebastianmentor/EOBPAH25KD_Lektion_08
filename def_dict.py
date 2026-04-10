from collections import defaultdict

# Skapa en defaultdict med int som standard (0)
räknare = defaultdict(int)

ord_lista = ["äpple", "banan", "äpple", "apelsin", "banan", "äpple"]

for ord in ord_lista:
    räknare[ord] += 1

print(räknare)

####
grupper = defaultdict(list)

par = [("a", 1), ("b", 2), ("a", 3), ("b", 4)]

for nyckel, värde in par:
    grupper[nyckel].append(värde)

print(grupper)