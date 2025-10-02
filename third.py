import random

get = list(map(int, input("Enter your six numbers with spaces ").split()))
print("Player's number: ",get)
num1 = random.randint(1,60)
num2 = random.randint(1,60)
num3 = random.randint(1,60)
num4 = random.randint(1,60)
num5 = random.randint(1,60)
num6 = random.randint(1,60)

roll = [num1,num2,num3,num4,num5,num6]

def match(get,roll):
    get = set(get) & set(roll)
    count = len(get)

    print("Winner's number: ",roll)

    if count == 6:
        prize = 10000000
        print(f"Prize: {prize:,}")
    else:
        print("Prize: ",count*1000)

match(get,roll)