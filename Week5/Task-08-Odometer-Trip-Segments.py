
"""
Task 08: Odometer Trip Segments

Description:
Generate trip segments by pairing adjacent
odometer readings and calculating the distance
traveled between each pair.

Concepts Used:
- Tuples
- Slicing
- List Comprehension
- zip()
"""

odometer = (1050, 1085, 1120, 1200, 1215)

result = [
    (start, end, end - start)
    for start, end in zip(odometer[:-1], odometer[1:])
]

print("Output:", result)
