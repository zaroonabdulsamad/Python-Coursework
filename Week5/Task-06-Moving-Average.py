"""
Task 06: Moving Average Calculation

Description:
Calculate the average stock price for every
contiguous window of size k. Store each result
as a tuple containing the starting index and
the average price rounded to 2 decimal places.

Concepts Used:
- List Slicing
- List Comprehension
- range()
- Tuple Creation
"""

prices=[100,102,104,103,105,110]
k=3

result=[
    (i, round(sum(prices[i:i+k]) / k, 2))
    for i in range(len(prices) - k + 1)
]
print("Output:", result)
