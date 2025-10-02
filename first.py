def Match(name1,name2):
    n1 = name1.replace(" ","").lower()
    n2 = name2.replace(" ","").lower()

    for ch in n1:
        if ch in n2:
            n1 = name1.replace(ch,"",1)
            n2 = name2.replace(ch,"",1)

            count_letter = len(n1) + len(n2)
            if count_letter == 0:
                print("Not compatible. Single forever </3")

            Flames = ["Friendship","Love","Affection","Marriage","Enemy","Sibling"]

            index = 0
            if len(Flames) > 1:
                index = (index + count_letter - 1) % len(Flames)
                Flames.pop(index)

                return Flames[0]


name1 = input("Your name: ")
name2 = input("Crush name: ")

print("Relationship: ",Match(name1,name2))
