import numpy as np
import multiprocessing as mp
import time

def multiply_row(args):
    row, B = args
    return np.dot(row, B)

if __name__ == "__main__":

    A = np.array([[1,2,3],
                  [4,5,6],
                  [7,8,9]])

    B = np.array([[9,8,7],
                  [6,5,4],
                  [3,2,1]])

    start = time.perf_counter()

    with mp.Pool(mp.cpu_count()) as pool:
        result = pool.map(multiply_row, [(row, B) for row in A])

    C = np.array(result)

    end = time.perf_counter()

    print("Result MIMD:\n", C)
    print("Execution Time:", end-start, "seconds")