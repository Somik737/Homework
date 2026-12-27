array = [5, -2, -3, 8, 0, -4, -1]

length = len(array)
index = 0

while(index<length):
    if array[index] < 0:
        array.pop(index)
        length-=1
    else: index+=1

print(array)