def pattern_1(n: int) -> None:
    for i in range(n):
        for j in range(n):
            print("*", end=' ')
        print(" ")

def pattern_2(n: int) -> None:
    for i in range(n):
        print(i * "*")

def pattern_3(n: int) -> None:
    for i in range(n + 1):
        for j in range(i):
            print(j+1,end="")
        print()

def pattern_4(n: int) -> None:
    for i in range(n+1):
        for j in range(i):
            print(i,end="")
        print()

def pattern_5(n: int) -> None:
    for i in range(n):
        print(n * "*")
        n -=1
def pattern_6(n: int) -> None:
    for i in range(n):
        for j in range(1,n-i+1):
            print(j,end="")
        print()
def pattern_7(n: int) -> None:
  for i in range(n):
    for j in range(n - i - 1):
      print(" ", end="")
    for j in range(2 * i + 1):
      print("*", end="")
    print()
def pattern_8(n: int) -> None:
    for i in range(n,0,-1):
        for j in range(n-i):
            print(" ",end="")
        for j in range(2 * i - 1):
            print("*",end="")
        print()
def pattern_9(n: int,func1,func2):
    func1(n)
    func2(n)
# pattern_9(5,pattern_7,pattern_8)

def pattern_10(n:int) -> None:
    for i in range(n * 2 - 1):
        if i >= n:
            for j in range(n * 2 - i - 1):
                print("*",end="")
        else:
            for j in range(i):
                print("*",end="")
        print()
# pattern_10(5)

def pattern_11(n: int) -> None:
    for i in range(n):
        if i % 2 == 0:
            start = 1
        else:
            start = 0
        for j in range(i+1):
            print(start,end=" ")
            start = 1 - start
        print()
# pattern_11(5)

def pattern_12(n: int) -> None:
    space = 2 * (n - 1)
    for i in range(n):
        for j in range(1,i+1):
            print(j,end="")
        for j in range(space):
            print(" ",end="")
        for j in range(i,0,-1):
            print(j,end="")
        print()
        space -=2


def pattern_13(n: int) -> None:
    num = 1
    for i in range(n+1):
        for j in range(i):
            print(num,end=" ")
            num +=1
        print()
# pattern_13(5)

def pattern_14(n:int) -> None:
    for i in range(n+1):
        for j in range(i):
            print(chr(ord("A")+j),end="")
        print()
# pattern_14(5)

def pattern_15(n : int) -> None:
    for i in range(n):
        for j in range(n-i):
            print(chr(ord("A")+j),end=" ")
        print()
# pattern_15(5)

def pattern_16(n: int) -> None:
    for i in range(n + 1):
        ch = ord("A") + i-1
        for j in range(i):
            print(chr(ch),end=" ")
        print()
# pattern_16(5)

def pattern_17(n:int) -> None:
    for i in range(n):
        # Add leading spaces to center the row.
        for j in range(n-i-1):
            print(" ", end="")
        # Print letters up to the middle, then back down.
        ch = ord("A")
        midpoint = i
        for j in range(2 * i + 1):
            print(chr(ch), end="")
            if j < midpoint:
                ch +=1
            else:
                ch -=1
        # Finish the row without adding extra blank lines.
        print()
# pattern_17(5)

def pattern_18(n:int) -> None:
    end_ch = ord("A") + n - 1
    print(end_ch)
    for i in range(n):
        for ch in reversed(range(end_ch,end_ch - i - 1,-1)):
            print(chr(ch),end=" ")
        print()


def pattern_19(n:int) ->None:
    initial_spaces = 0
    for i in range(n):
        stars = "*" * (n - i)
        print(stars, end="")
        print(" " * initial_spaces, end="")
        print(stars)
        initial_spaces += 2
    initial_spaces = 2 * (n - 1)
    for i in range(n):
        stars = "*" * (i + 1)
        print(stars, end="")
        print(" " * initial_spaces, end="")
        print(stars)
        initial_spaces -= 2
def pattern_20(n:int) -> None:
    for i in range(2*n-1):
        stars = i + 1 if i < n else 2 * n - i - 1
        spaces = 2 * (n - stars)
        print("*" * stars + " " * spaces + "*" * stars)
def pattern_21(n: int) -> None:
    for i in range(n):
        for j in range(n):
            if i == 0 or j == 0 or i == n-1 or j == n-1:
                print("*",end="")
            else:
                print(" ",end="")
        print()

if __name__ == "__main__":
    pattern_12(5)
    pattern_18(5)
    pattern_19(5)
    pattern_20(5)
    pattern_21(4)
    