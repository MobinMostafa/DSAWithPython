
x = 10
print(x)
x = "hellow"
print(x)

a = b = 0
print(a)
print(b)

# tuple unpacking
m, n = 3, 4 
print(m)
print(n)


# swap without a temp variable

m,n = n,m
print(m)
print(n)

 # first=1, rest=[2,3,4]

first, *rest = [1,2,3,4,5]
print("First:", first)
print("Rest:", rest)
