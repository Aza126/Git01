import pandas as pd 
import numpy as np 
import time 

# Tao 1 trieu dong du lieu ao bang NumPy 
data = np.random.rand(1000000)

# Cach 1: Dung vong lap Python (Cham)
start = time.time()
result = [x * 2 for x in data]
print(f"Vong lap mat: {time.time() - start:.4f} giay")

# Cach 2: Vector hoa bang NumPy/Pandas (Nhanh)
start = time.time()
result = data * 2
print(f"Vector hoa mat: {time.time() - start:.4f} giay")

