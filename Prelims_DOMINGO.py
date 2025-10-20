def passName():
    print("Hello dear customer!")
    name = input("What is your name?: ")

    return name

def passAge():
    age = int(input("What is your age?: "))
    return age

def passStatus():
    status = int("What is your status?:\n" \
    "[1]Single\n" \
    "[2]Married\n" \
    "[3]Widowed")
    if(status < 1 and status > 3):
        print("invalid")
    elif(status == 1):
        return "Single"
    elif(status == 2):
        return "Married"
    else:
        return "Widowed"

def passTicket():
    ticket = int("What class are you flying in?:\n" \
    "[1]Economy\n" \
    "[2]Business" \
    "[3]First Class")

    if(ticket < 1 and ticket > 3):
        print("invalid")
    elif(ticket == 1):
        return 5000
    elif(ticket == 2):
        return 10000
    else:
        return 20000

def passLuggage():
    weight = float(input("How much does your luggage weigh in terms of kilograms?: "))
    
    return weight

name1 = passName()
age1 = passAge()
stat1 = passStatus()
ticket1 = passTicket()
x = passLuggage()

def lugPrice(x, ticket1):
    if(x <= 10):
        return ticket1
    elif(x > 10):
        x -= 10
        y = ((x/1) * 100) + ticket1
        return y

z = lugPrice()

def printing(name1, age1, stat1, z):
    print(f"Name: {name1}")
    print(f"Age: {age1}")
    print(f"Status: {stat1}")
    print(f"ticket price: {z}")

printing()