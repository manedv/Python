import time
import os

def SumCube(No):
    print("PID is ",os.getpid())
    Sum = 0
    for i in range (1,No+1):
        Sum = Sum + (i**3)
    return Sum


def main():
    start_time = time.perf_counter()
    Data = [10000000,200000000,30000000,40000000]
    Result = []

    

    for No in Data:
        ret =  SumCube(No)
        Result.append (ret)
    print(Result)
    end_time = time.perf_counter()

    print(f"Time required {end_time-start_time :.4f}")
   
if __name__ == "__main__":
    main()