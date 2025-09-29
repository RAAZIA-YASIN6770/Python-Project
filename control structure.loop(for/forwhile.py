# for loop
name=["ali","arham","zara"]
for n in name:
    print(n)

# while loop
def prime_factor(n):
    factors=[]
    i=2
    while n>1:
        if n%i==0:
            factors.append(i)
            n//=i
        else:
            i+=1
    return factors

# or
i=1
while i<=5:
    print(i)
    i+=1
