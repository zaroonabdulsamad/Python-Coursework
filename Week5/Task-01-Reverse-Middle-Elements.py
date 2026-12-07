"""
Task 01: Reverse Middle Elements

Description:
Remove the first two and last two readings
from a list and return the remaining elements
in reverse order.

Concepts Used:
- List Slicing
"""

times = [120, 45, 32, 28, 41, 39, 35, 210]
result=times[5:1:-1]
print("output:",result)
