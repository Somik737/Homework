days = int(input("Введите количество дней: "))

temperature = []


for i in range(days):
    temperature.append(int(input(f"Введите температуру за день {i+1}: ")))

min_value = temperature[0]
max_value = temperature[0]
for item in temperature:
    if(item<min_value): min_value = item
    if(item>max_value): max_value = item


print(min_value, max_value)
