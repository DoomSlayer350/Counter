inp = input("Define the range \n")
inp = int(inp)
def countin(inp):
    count = 0
    def counter():
        nonlocal inp
        nonlocal count
        print(count)
        while count != inp:
            count += 1
            print(count)
        else:
            print(count)
            return count
    return counter
counter = countin(inp)
count = counter()
