"""
Task 05: Matrix Processing

Description:
Perform two operations on a square matrix:
1. Extract the primary diagonal elements.
2. Flatten the matrix and extract only even numbers.

Concepts Used:
- 2D Lists (Matrices)
- List Comprehension
- Nested List Comprehension
"""

matrix=[[1,2,3],[4,5,6],[7,8,9]]
diagonal=[matrix[i][i] for i in range(len(matrix))]
even=[n for row in matrix for n in row if n%2==0]
print("Diagonal:",diagonal)
print("Even:",even)