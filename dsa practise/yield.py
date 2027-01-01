def count_upto_n(n):
    i=0
    while(i<=n):
        yield i
        i+=1

obj=count_upto_n(1)

for i in count_upto_n(4):
    print(i)

