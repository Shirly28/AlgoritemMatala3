#2

import numpy as np

def create_array_234():
    arr = np.arange(24).reshape(2, 3, 4)
    return arr

if __name__ == "__main__":
    result = create_array_234()
    print(result.shape)
    print(result)


#3

import numpy as np

def matrix_multiply_naive(A, B):
    rows_A, cols_A = A.shape
    rows_B, cols_B = B.shape

    if cols_A != rows_B:
        return None

    C = np.zeros((rows_A, cols_B))

    for i in range(rows_A):
        for j in range(cols_B):
            for k in range(cols_A):
                C[i, j] += A[i, k] * B[k, j]
    
    return C

if __name__ == "__main__":
    matrix_a = np.array([[1, 2], [3, 4]])
    matrix_b = np.array([[5, 6], [7, 8]])
    
    result = matrix_multiply_naive(matrix_a, matrix_b)
    
    if result is not None:
        print(result)


#6

def matrix_multiplication_cost_2(dimensions):
    if len(dimensions) != 3:
        return None
    
    m, n, p = dimensions
    cost = m * n * p
    return cost

if __name__ == "__main__":
    dims = [10, 30, 5]
    result = matrix_multiplication_cost_2(dims)
    if result is not None:
        print(result)


#7

Self.titles = [f"A{i+1}: {dimensions[i]}x{dimensions[i+1]}" for i in range(len(dimensions) - 1)]  # pyright: ignore[reportUndefinedVariable]

#8

def add_ops_range(self):
    n = len(self.titles)
    for i in range(n):
        for j in range(i + 1, n):
            self.table[i][j]["range"] = (i, j)


#9

def calculate_one_multiplication_cost(self):
    n = len(self.titles)
    for i in range(n - 1):
        j = i + 1
        m, n_dim, p = self.dimensions[i], self.dimensions[i+1], self.dimensions[i+2]
        cost = m * n_dim * p
        self.table[i][j]["cost"] = cost
        self.table[i][j]["optimized"] = f"A{i+1}xA{j+1}"


#10

def calculate_multiplication_cost(self, num_multiplications):
    n = len(self.titles)
    for i in range(n - num_multiplications):
        j = i + num_multiplications
        self.table[i][j]["cost"] = float('inf')
        for k in range(i, j):
            left_cost = self.table[i][k].get("cost", 0)
            right_cost = self.table[k+1][j].get("cost", 0)
            current_mult_cost = self.dimensions[i] * self.dimensions[k+1] * self.dimensions[j+1]
            total_cost = left_cost + right_cost + current_mult_cost
            
            if total_cost < self.table[i][j]["cost"]:
                self.table[i][j]["cost"] = total_cost
                left_opt = self.table[i][k].get("optimized", f"A{i+1}")
                right_opt = self.table[k+1][j].get("optimized", f"A{j+1}")
                self.table[i][j]["optimized"] = f"({left_opt}x{right_opt})"

def main():
    dims = [50, 10, 25, 45, 8]
    solver = MatrixMultiplicationTable(dims) # type: ignore
    solver.add_ops_range()
    solver.calculate_one_multiplication_cost()
    
    for n_mult in range(2, len(dims)):
        solver.calculate_multiplication_cost(n_mult)


        