"""
Task 03: Tuple Value Swapping

Description:
Swap the x and y values for any coordinate
point where x is greater than y. Leave all
other points unchanged.

Concepts Used:
- Tuples
- Conditional Expressions
- List Comprehension
"""

points=[(2,5),(8,3),(4,4),(9,1)]
result=[(x,y) for x,y in points if x>y]
print("Output:",result)