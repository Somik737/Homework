temperatures = [-5, -12, -3, -8, -12, -3]

max_index = 0
min_index = 0
for index in range (0, len(temperatures)):
    if temperatures[index] > temperatures[max_index]:
        max_index = index
    if temperatures[index] < temperatures[min_index]:
        min_index = index

print(f"Minimum: {temperatures[min_index]}, день {min_index+1}")
print(f"Maximum: {temperatures[max_index]}, день {max_index+1}")