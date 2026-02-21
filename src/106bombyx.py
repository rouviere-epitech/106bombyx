import sys

def usage(flag:str):
    if flag == "-h":
        with open('usage.txt', 'r') as f:
            print(f.read())
        exit(0)

def main():
    if len(sys.argv) == 2 and sys.argv[1] == "-h":
        usage()

    if len(sys.argv) < 2 or len(sys.argv) > 4:
        print("Bad usage !")
        exit(84)

    if len(sys.argv) == 3:
        try :
            n = int(sys.argv[1])
        except:
            print("Bad Usage")
            exit(84)
        k = float(sys.argv[2])
        if k < 1 or k > 4 or n < 0:
            print("Bad Usage")
            exit(84)

        for i in range (1, 101):
            print(f"{i} {n:.2f}")
            n = (k * n * (1000 - n)) / 1000
        exit(0)

    if len(sys.argv) == 4:
        try:
            n = int(sys.argv[1])
            i0 = int(sys.argv[2])
            i1 = int(sys.argv[3])
        except:
            print("Bad Usage")
            exit(84)
        k = 1.0
        if i0 > i1 or i0 < 0 or i1 < 0 or n < 0:
            print("Bad Usage")
            exit(84)

        while (k <= 4):
            x = n
            for i in range (1, i1 + 1):
                if i >= i0:
                    print(f"{k:.2f} {x:.2f}")
                x = (k * x * (1000 - x)) / 1000
            k += 0.01
        exit(0)
    exit(84)

main()