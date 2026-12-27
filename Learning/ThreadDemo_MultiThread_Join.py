#import threading  JOIN, real multi threading 
import time
import threading

def SumEven(No):
    print("++Sum Odd thread started++")
    Sum = 0
    for i in range (2,No,2):
        Sum = Sum+i
    #return Sum
    print("Sum of even elements : ",Sum)

def SumOdd(No):
    print("--SumEven thread started--")
    Sum = 0
    for i in range (1,No,2):
        Sum = Sum+i
    #return Sum
    print("Sum of Odd elements : ",Sum)

def main():
    print("===Main thread started===")
    start_time = time.perf_counter()
    t1 = threading.Thread(target=SumEven,args=(900000000,))
    t2 = threading.Thread(target=SumOdd,args=(900000000,))
   
    #SumEven(900000000)
    #SumOdd(900000000)

    t1.start()
    t2.start()

    t1.join() # join for waiting the completing of thread
    t2.join()


    end_time = time.perf_counter()

    print(f"Time Required: {end_time-start_time : .4f}")
    print("===Main thread Terminated===")
if __name__ == "__main__":
    main()