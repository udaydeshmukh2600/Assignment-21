import threading

def Maximum(Data):
    Max = Data[0]

    for i in Data:
        if i > Max:
            Max = i

    print("Maximum Element:", Max)


def Minimum(Data):

    Min = Data[0]

    for i in Data:
        if i < Min:
            Min = i

    print("Minimum Element:", Min)


def main():
    Size=int(input("Enter a number of elements:"))

    Data=[]


    for i in range (Size):
        No=int(input("Enter a number"))
        Data.append(No)

    t1=threading.Thread(target=Maximum,args=(Data,)) 
    t2=threading.Thread(target=Minimum,args=(Data,))  

    t1.start()
    t2.start()

    t1.join()
    t2.join()    
     

if __name__=="__main__":
    main()