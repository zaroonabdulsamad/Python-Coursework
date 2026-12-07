"""
Task 02: List Slice Assignment

Description:
Replace every second task starting from index 1
with "completed" and insert "audit" immediately
after the third element without overwriting
existing items.

Concepts Used:
- List Slicing
- Slice Assignment
- List Mutation
"""

tasks = ["done","pending","done","pending","done","pending"]
tasks[1::2]=["Completed","Completed","Completed"]
tasks[3::3]=["Audit"]
print("Output:",tasks)