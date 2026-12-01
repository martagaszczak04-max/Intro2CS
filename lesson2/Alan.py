# Ticket Maschine 
age = 22
if age < 12:
    print("Child ticket")
else:
    print("Adult ticket")
is_student = False
if is_student:
    print("Student discount")
day = "Sat"
if day == "Mon":
    print("Weekend price")
else:
    print("Weekday price")

#Greeting Machine
language = "German"
if language == "English":
    print("Hello")
elif language == "Spanish":
    print("Hola")
elif language == "Turkish":
    print("Merhaba")
elif language == "German":
    print("Hallo")
else:
    print("I do not know this language")

#Plural Machine
word = "cat"
irregular = {"child": "children", "man": "men"}
if word in irregular:
    print(irregular[word])
elif word[-1] in ("s", "x", "z"):
    print(word + "es")
elif word[-1] == "y" and word[-2] not in ("a", "e", "i", "o", "u"):
    print(word[:-1] + "ies")
else:
    print(word + "s")
