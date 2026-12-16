import re

with open("input.txt", "r", encoding="utf-8") as f:
    data = f.readlines()

list = []

for number in data:
    found = False
    number = re.search("\d+", number)[0]
    for tuple in list:
        if(tuple[0] == number):
            tuple[1] += 1
            found = True
            break

    if(not found):
        pair = [number, 1]
        list.append(pair)

for i in range(len(list)):
    j = i
    while j > 0:
        if(list[j][1] > list[j-1][1]):
            aux = list[j-1]
            list[j-1] = list[j]
            list[j] = aux
        j = j - 1

res1 = int(list[0][0]) * int(list[1][0]) * int(list[2][0])
print(res1)

res2 = int(list[len(list)-1][0]) * int(list[len(list)-2][0]) * int(list[len(list)-3][0])
j = len(list) - 5
while j < len(list):
    print(str(list[j-1][0]) + " " + str(list[j-1][1]))
    j += 1

print(res2)