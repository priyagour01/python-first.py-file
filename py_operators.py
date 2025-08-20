# Arithemetic Operatosr
a = 10
b = 5
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a**b)
print(a%b)
print(a//b)

# Comparison Operatoss
a = 10
b = 5
print(a==b)
print(a!=b)
print(a>b)
print(a<b)
print(a>=b)
print(a<=b)

# Logical Operators
a = 10
b = 20
print("AND Operator Examples:")
print(a > 5 and b > 15)   # True  (dono hi sahi h)
print(a > 15 and b > 15)  # False (first condition galat hai)
print()

# --- OR Operator ---
print("OR Operator Examples:")
print(a > 5 or b > 25)    # True  (first sahi h)
print(a > 15 or b > 15)   # True  (second sahi h)
print()

# --- NOT Operator ---
print("NOT Operator Examples:")
print(not(a > 5))         # False (but a > 5 True h, not ne ulta kar diya)
print(not(b < 15))        # True  (but b < 15 False h, not ne ulta kar diya)
print(not False)          # True
print(not True)           # Fa

# Assignment Operators
# 1. = (Simple Assignment)
# kisi variable ko value dene ke liye
a = 10
print(a)

# 2. += (Add and Assign)
# Variable ki current value me add karkkr usi me assign karta h
x = 5
x += 3   # x = x + 3
print(x)

# 3. -= (Subtract and Assign)
# Variable ki value me se minus assign karta hai
x = 10
x -= 4   # x = x - 4
print(x)   

# 4. *= (Multiply and Assign)
# Variable ki value ko multiply karke assign karta ।
x = 6
x *= 2   # x = x * 2
print(x)   

# 5. /= (Divide and Assign)
# Divide karke assign karta hai (result humesa float aata hai)।
x = 20
x /= 5   # x = x / 5
print(x)  

# 6. //= (Floor Divide and Assign)
# Floor division (quotient without decimal) karke assign karta hai।
x = 20
x //= 3   # x = x // 3
print(x) 

# 7. %= (Modulo and Assign)
# Division ke baad remainder (bacha part) assign karta hai
x = 20
x %= 3   # x = x % 3
print(x) 

# 8. =** (Power and Assign)
# Exponentiation (power) karke assign karta h
x = 2
x **= 3   # x = x ** 3
print(x)

# 9. &=, |=, ^=, >>=, <<= (Bitwise Assignment)
# ye bitwise operations ke sath assignment karte h
x = 5   # (binary 0101)
x &= 3  # (binary 0011) → 0101 & 0011 = 0001
print(x)

# = → Simple assignment (value dena)
# *+=, -=, =, /= → Calculation karke assign
# //=, %=, *= → Floor division, Modulus, Power assign
# &=, |=, ^=, <<=, >>= → Bitwise assignment
