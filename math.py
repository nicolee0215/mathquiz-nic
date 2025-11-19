# math game  
import random

limit = 5 

while True:
    print("1. Main")
    print("2. Quit")

    cois = int(input("= "))
    if cois == 1:
        print("---Level---")
        print("1. Easy")
        print("2. Medium")
        print("3. Hard")
        print("4. Extreme")
        play = int(input("= "))

        if play == 1:
            print("Level Easy")

            while limit > 0:
                x = random.randint(1,10)
                y = random.randint(1,10)

                print(x,"+",y)
                ans = int(input("= "))

                if ans == x+y:
                    print("the answer is",x+y)
                    print("Greet! ")
                    break
                else:
                    limit -= 1
                    print("coba lagi!")
                    print("limit tersisa:", limit)
                    print("soal baru...\n")

            if limit == 0:
                print("Limit habis! Game over.")
                break

        # ================== LEVEL MEDIUM ==================
        if play == 2:
            print("Level Medium")

            while limit > 0:
                x = random.randint(1,10)
                y = random.randint(1,10)

                print(x,"*",y,"+",x,"/",x)
                hsl = int(input("="))

                if hsl == x*y + x /x:
                    print("The awnser is", x*y + x /x)
                    print("Very nice!")
                    break
                else:
                    limit -= 1
                    print("Salah!")
                    print("limit tersisa:", limit)
                    print("soal baru...\n")

            if limit == 0:
                print("Limit habis! Game over.")
                break


        # ================== LEVEL HARD ==================
        if play == 3:
            print("Level Hard")

            while limit > 0:
                x = random.randint(1,10)
                y = random.randint(1,10)

                print(y,"+",x,"*",y,"-",x,"/",y)
                hsl = float(input("= "))

                if hsl == y + x * y - x / y:
                    print("The awnser is", y + x * y - x / y)
                    print("Amazing!")
                    break
                else:
                    limit -= 1
                    print("Salah!")
                    print("limit tersisa:", limit)
                    print("soal baru...\n")

            if limit == 0:
                print("Limit habis! Game over.")
                break


        # ================== LEVEL EXTREME ==================
        if play == 4:
            print("Level Extreme")

            while limit > 0:
                x = random.randint(1,10)
                y = random.randint(1,10)

                print(x,"*",y,"/",x,"+",y,"*",x,"+",x,"/",y)
                hsl = float(input("= "))

                if hsl == x * y / x + y * x + x / y:
                    print("The awnser is", x * y / x + y * x + x / y)
                    print("You are a genius!")
                    break
                else:
                    limit -= 1
                    print("Salah!")
                    print("limit tersisa:", limit)
                    print("soal baru...\n")

            if limit == 0:
                print("Limit habis! Game over.")
                break

            else:
                print("thk for playing :)")
                break

    if cois == 2:
        print("ididihdih. Main ga loeh!!!")