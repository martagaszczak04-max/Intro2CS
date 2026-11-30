words = 100
days = 0 
while words < 1000: 
    words =  words - words * 0.02 + 30
    days += 1
print("Days:", days)
print("Words:", round(words, 1))
