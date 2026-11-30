age = 5
if age < 12:
    print("Child ticket")
else:
    print("Adult ticket")

is_student = False
if is_student:
    print("Student discount")

day = "Sat"
if day == "Sat":
    print("Weekend price")
else:
    print("Weekday price")

language = "english"
if language == "English":
    print("Hello")
elif language == "Polish":
    print("Cześć")
elif language == "Spanish":
    print("Hola")
elif language == "German":
    print("Hallo")
elif language == "Turkish":
    print("Merhaba")
else:
    print("I do not know this language yet")

    word = "cat"
irregular = {"child": "children", "mouse": "mice"}

if word in irregular:
    print(irregular[word])
elif word[-1] in ("s", "x", "z"):
    print(word + "es")
elif word[-1] == "y" and word[-2] not in ("a", "e", "i", "o", "u"):
    print(word[:-1] + "ies")
else:
    print(word + "s")