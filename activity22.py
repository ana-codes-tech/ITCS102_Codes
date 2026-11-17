anime_type = ["isekai", "adventure", "scifi", "manwha"]
anime_title = []

while True:
    ans = input("Do you know any anime --> (yes/no) ")

    if ans.lower() == "yes":
        print("what us its type --> select from the list ")
        for x in anime_type:
            print(x)

        a_type = input("type--> ")

        title = input("What is the title of the anime? --> ")
        anime_title.append(title)
        continue
    else:
        print("Thank you")
        print("So far you have encoded the following")
        for x in anime_title:
            print(x)
        break