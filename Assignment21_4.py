import threading
Sum=0
Product=1
def Summation(Data):
    global Sum
    for i in Data:
        Sum = Sum + i
      
      


def Multiplication(Data):
    global Product
    for i in Data:
        Product = Product * i
     


def main():
    Size=int(input("Enter number of elements:"))
    Data=[]

    for i in range(Size):
        No=int(input("Enter a Number:"))
        Data.append(No)

    t1=threading.Thread(target=Summation,args=(Data,))    
    t2=threading.Thread(target=Multiplication,args=(Data,))  

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("Sum =", Sum)
    print("Product =", Product)


if __name__=="__main__":
    main()