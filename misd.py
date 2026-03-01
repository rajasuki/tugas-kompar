import numpy as np
import time

A = np.array([[1,2,3],
              [4,5,6],
              [7,8,9]])

def instruksi1(data):
    return data * 2

def instruksi2(data):
    return data + 5

def instruksi3(data):
    return np.sqrt(data)

start = time.perf_counter()

R1 = instruksi1(A)
R2 = instruksi2(A)
R3 = instruksi3(A)

end = time.perf_counter()

print("Instruction 1:\n", R1)
print("Instruction 2:\n", R2)
print("Instruction 3:\n", R3)
print("Execution Time:", end-start, "seconds")