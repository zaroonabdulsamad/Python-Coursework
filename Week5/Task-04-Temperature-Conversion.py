"""
Task 04: Temperature Conversion

Description:
Extract valid numeric temperature readings,
convert Celsius into Fahrenheit, and round
each result to 1 decimal place.

Concepts Used:
- List Comprehension
- Conditional Filtering
- Type Checking
- Temperature Conversion
"""

raw_temps=[22.5,"ERR",18.0,None,30.2,"ERR",0.0]
result=[
    round(i*1.8+32,1)
    for i in raw_temps
    if isinstance(i,(int,float))
]
print("Output:",result)