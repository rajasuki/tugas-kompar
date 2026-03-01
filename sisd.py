import numpy as np
import time

A = np.array([[1,2,3],
              [4,5,6],
              [7,8,9]])

B = np.array([[9,8,7],
              [6,5,4],
              [3,2,1]])

def serial_matrix(A, B):
    C = np.zeros((3,3))
    for i in range(3):
        for j in range(3):
            for k in range(3):
                C[i][j] += A[i][k] * B[k][j]
    return C

start = time.perf_counter()
C = serial_matrix(A,B)
end = time.perf_counter()

print("Result SISD:\n", C)
print("Execution Time:", end-start, "seconds")