import numpy as np
import time

A = np.array([[1,2,3],
              [4,5,6],
              [7,8,9]])

B = np.array([[9,8,7],
              [6,5,4],
              [3,2,1]])

start = time.perf_counter()
C = np.dot(A,B)
end = time.perf_counter()

print("Result SIMD:\n", C)
print("Execution Time:", end-start, "seconds")