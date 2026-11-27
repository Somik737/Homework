a,b,c = map(int, input("Введите 3 числа: ").split())

max_num = a
min_num = a
average_num = 0

if b > max_num:
    max_num = b
if c > max_num:
    max_num = c

if b < min_num:
    min_num = b
if c < min_num:
    min_num = c

if a != max_num and a != min_num:
    average_num = a
elif b != max_num and b != min_num:
    average_num = b
else:
    average_num = c

print(f"Max: {max_num}, Average: {average_num}, Min: {min_num}")