num = [12, 3, 15, 5, 11, 6]

for i in range(len(num)-1):
    for j in range(len(num)-1-i):

        if num[j] > num[j+1]:
            temp = num[j]
            num[j] = num[j+1]
            num[j+1] = temp

print("Ascending Order:", num)


for i in range(len(num)-1):
    for j in range(len(num)-1-i):

        if num[j] < num[j+1]:
            temp = num[j]
            num[j] = num[j+1]
            num[j+1] = temp

print("Descending Order:", num)