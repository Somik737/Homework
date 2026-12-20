amount = int(input("Введите количество чисел: "))

numbers = []
even = 0

for i in range(amount):
    numbers.append(int(input(f"Введите число {i+1}: ")))

for item in numbers:
    if(item%2==0): even+=1


print(even)
