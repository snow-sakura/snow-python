def add_number(a,b):
    c = a + b
    d = c + 1
    e = d + 1
    return c, d, e
res1 = add_number(1,2)
print(res1)
c, d, e = add_number(1,2)
print(c,d,e)