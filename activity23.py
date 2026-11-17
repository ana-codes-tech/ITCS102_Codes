#part1
#passengers_part1 = ["Ana", "Ben", "Carla"]
#list = []

#passengers_part1.append("Dan")
#print(passengers_part1)
#passengers_part1.insert(1,"Lola")
#print(passengers_part1)
#passengers_part1.pop(1)
#print(passengers_part1)

#part2
print("----------The Interactive Jeepney----------")
route =["Terminal", "Perez Park", "Pacific Mall"]
passengers =[]
SEATS = 6
FARE = 13
total = 0

while True:
    print()
    print("Sakay:", passengers)
    print(len(passengers), "of", SEATS, "seat")
    print("1 Sakay 2 Priority seat 3 Para po!")
    print("4 Baba sa pinto 5 Baba sa harap")
    print("6 Seat check 7 Balikan 8 Exit")
    choice = input("choice: ")

    if choice == "1":
        if len(passengers) == SEATS:
            print("Full")
        else:
            name = input("Name: ")
            passengers.append(name)
            total += FARE
            print(name, "boarded at the back")

    elif choice == "2":
        if len(passengers) == SEATS:
            print("Sorry priority seat taken")
        else:
            name = input("Name: ")
            passengers.insert(0, name)
            discount = FARE * 0.002
            total -= discount 
            print(name, "Took the priority seat, fare discounted")

    elif choice == "3":
        name = input("Who is getting off: ")
        if name in passengers:
            passengers.remove(name)
            print(name, "got off.Bye")
        else:
            print(name, "not on board")
    elif choice == "4":
        if len(passengers) == 0:
            print("Jeep is empty")
        else:
            left = passengers.pop()
            print(left, "got off at the door")

    elif choice == "5":
        if len(passengers) == 0:
            print("Jeep is empty")
        else:
            front = passengers.pop(0)
            print(front, "got off at the front")

    elif choice == "6":
        for i in range(len(passengers)):
            print("Seat", i + 1, passengers[i])

    elif choice == "7":
        route.reverse()
        print("Route:", route)

    elif choice == "8":
        print("Total fare today:", total)
        break
    else:
        print("Invalid Choice")

    print("You chose option:", choice, "Name is:" name, "Total Fare is" , total)