a, b, c = 5, 10, 20


# a, b = b, a
a += 5          # a = a + 5
a -= 5          # a = a - 5
a *= 5          # a = a * 5
a /= 5          # a = a / 5
a %= 5          # a = a % 5
a **= 5         # a = a ** 5
a //= 5         # a = a // 5

values = (1, 2, 3, 4, 5, 6)

a, b, *c = values

print(a,b,c)