words = 100
days = 0 
while words < 1000: 
    words =  words - words * 0.02 + 30
    days += 1
print("Days:", days)
print("Words:", round(words, 1))
# Shopping Basket
prices = [2.50, 4.99, 8.50, 12.21, 21.50, 25.00]
total = 0
expensive = 0
for price in prices:
    print(price)
    total += price 
    if price > 10:
        expensive += 1

avarage = total / len(prices)
print("Total:", total)
print("Avarage:", avarage)
print("Prices above 10:", expensive)





    

