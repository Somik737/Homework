scores = [10, 40, 20, 50, 30]

total = 0
avg_num = 0
above_avg = []
above_avg_len = 0


for item in scores: 
    total+=item
avg_num = total / len(scores)


for item in scores: 
    if item > avg_num:
        above_avg.append(item)  
above_avg_len = len(above_avg)




print(f"Среднее: {avg_num}")
print(f"Выше среднего: {above_avg}")
print(f"Количество: {above_avg_len}")

if above_avg_len == 0:
    print("Максимум среди подходящих отсутствует")
else:
    max_score = above_avg[0]

    for item in above_avg:  
        if item > max_score:
            max_score = item
    print(f"Максимум среди подходящих: {max_score}")
