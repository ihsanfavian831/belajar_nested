#nexted
max = int(input("jumlah bintang: "))
for i in range(max):
    for s in range(i):
        print(" ", end=" ")
    for j in range(max - i):
        print("*", end=" ")
    print()

