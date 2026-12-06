# big integers just work

print (2**100)


# 3 -4 (floor division)

print(7 // 2, -7 // 2) 

# 1 2 (result has sign of divisor)

print(7 % 3, -7 % 3) 

# (3, 2)

print(divmod(17, 5)) 

# 2 4 (banker's rounding) 
print(round(2.5), round(3.5))

# True
import math

print(math.isclose(0.1 + 0.2, 0.3)) 

 # 6 9

print(math.gcd(12, 18), math.isqrt(99)) 

# common sentinel in algorithms

INF = float("inf") 
