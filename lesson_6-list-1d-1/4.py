amount = int(input("Введите количество чисел: "))

numbers = []

for i in range(amount):
    numbers.append(int(input(f"Введите число {i+1}: ")))

for i in range (len(numbers)):
    if numbers[i]<0: numbers[i]=0


print(numbers)
