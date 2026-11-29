int_a = int(input("a: "))
int_b = int(input("b: "))

result_a = 100
a_i = 100
while a_i < 500:
    result_a += a_i + 1
    a_i += 1

result_b = int_a
b_i = int_a
while b_i < 500:
    result_b += b_i + 1
    b_i += 1

result_c = -10
c_i = -10
while c_i < int_b:
    result_c += c_i + 1
    c_i += 1


result_d = int_a
d_i = int_a
while d_i < int_b:
    result_d += d_i + 1
    d_i += 1


print(result_a, result_b, result_c, result_d)