x = input("It's Batman v Superman!\nCast your vote, B or S: ")

match x:
    case "B":
        print("You chose Batman")
    case "S":
        print("You chose Superman")
    case _ if x != "B" or x != "S":
        print("Choose either 'B' or 'S'.\nRe-run the program to cast vote.")

if x == "B":
    print("Yeah Boi")
elif x == "S":
    print("But Batman would beat Superman🫵💪💪\nGood bye")
