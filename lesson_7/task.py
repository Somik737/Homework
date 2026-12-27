import random

array = [ ]
for _ in range(10):
    array.append(random.randint(0, 100))
    
print(f"Original array: {array}")

for first_index in range(0, len(array) - 1):
    min_index = first_index

    for second_index in range(first_index+1, len(array)):
        if array[second_index] < array[min_index]:
            min_index = second_index

    if array[min_index] < array[first_index]:
        saved_second_num = array[min_index]
        array[min_index] = array[first_index] 
        array[first_index] = saved_second_num 


print(f"Sorted array: {array}")
