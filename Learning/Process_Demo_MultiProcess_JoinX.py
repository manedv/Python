#import multiprocessing  JOIN, real multi _multiprocessing 
import multiprocessing
import os

from time import time

def SumEven():
    print("+++ Sum even Process started with PID : ",os.getpid())
    print("PID of Parent process of SumEven is : ",os.getppid())

def SumOdd():
    print("--- SumOdd Process started with PID : ",os.getpid())
    print("PID of Parent process of SumOdd is : ",os.getppid())


def main():
    print("===Main Process started with PID : ",os.getpid())
    print("PID of Parent process of main process is : ",os.getppid())
    
    t1 = multiprocessing.Process(target=SumEven)
    t2 = multiprocessing.Process(target=SumOdd)

    t1.start()
    t2.start()

    t1.join() #
    t2.join()

    print("===Main Process Terminated===")

if __name__ == "__main__":
    main()