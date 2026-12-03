N = int(input("What is the total number of individuals in the ecosystem?\n"))
spec_num = input("What is the number of species?\n")
sum = 0
for _ in range(0, int(spec_num)):
   n = int(input("How many individuals are there in the species"))
   one = n/N
   two = one**2
   sum += two
print(1-sum)