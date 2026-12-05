def max_front(n):
    a = [1] * n +[-1]
    c = b = 1
    for x in a[1:]:
        c = max(x,c + x)
        b = max(b,c)
    return b

n = int(input("n:"))
print(max_front(n))