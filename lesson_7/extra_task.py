import random

array = [ ]
for _ in range(10):
    array.append(random.randint(0, 100))
    
print(f"Original array: {array}")

for first_index in range(0, len(array) - 1):
    max_index = first_index

    for second_index in range(first_index+1, len(array)):
        if array[second_index] > array[max_index]:
            max_index = second_index

    if array[max_index] > array[first_index]:
        saved_second_num = array[max_index]
        array[max_index] = array[first_index] 
        array[first_index] = saved_second_num 


print(f"Sorted array: {array}")
