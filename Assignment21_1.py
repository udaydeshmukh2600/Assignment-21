import threading

def ChkPrime(No):
    Count = 0

    for i in range(1, No + 1):
        if No % i == 0:
            Count = Count + 1

    if Count == 2:
        return True
    else:
        return False


def Prime(Data):

    print("Prime Numbers:")

    for i in Data:
        if ChkPrime(i):
            print(i, end=" ")

    print()


def NonPrime(Data):

    print("Non Prime Numbers:")

    for i in Data:
        if ChkPrime(i) == False:
            print(i, end=" ")

    print()


def main():

    Size = int(input("Enter Number of Elements: "))

    Data = []

    for i in range(Size):
        No = int(input("Enter Number: "))
        Data.append(No)

    t1 = threading.Thread(target=Prime, args=(Data,))
    t2 = threading.Thread(target=NonPrime, args=(Data,))

    t1.start()
    t2.start()

    t1.join()
    t2.join()


if __name__ == "__main__":
    main()