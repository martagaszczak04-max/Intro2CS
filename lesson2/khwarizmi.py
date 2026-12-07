#leitner machine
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
# plural machine 2
words =["bus", "box", "city", "day", "cat", "buzz", "child", "mouse"]
plurals = []
# 1 loop for each word find plural
for word in words:  
    if word.endswith("s") or word.endswith("x") or word.endswith("z"):
        plural = word + "es"
    elif word.endswith("y") and word[-2] not in ("a", "e", "i", "o", "u"):
        plural = word[:-1] + "ies"
    elif word == "child":
        plural = "children"
    elif word == "mouse":
        plural = "mice"
    else:
        plural = word + "s"
    plurals.append(plural)
    print(word, plural) 
    # 2 loop, vowels
    for plural in plurals:
        vowels = 0 
        for letter in plural:
            if letter in "aeiou":
                vowels += 1
        print(plural, vowels)
# 3 loop, sum of lengths to 30 
total = 0
index = 0
while total < 30 and index < len(plurals):
    total += len(plurals[index])
    index += 1
print(index)


        


    

