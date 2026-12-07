
"""
Task 07: Player Ranking System

Description:
Filter out inactive players, sort active players
from highest to lowest score, select the top 3,
and format each entry with its rank, username,
and score.

Concepts Used:
- List Comprehension
- Filtering
- Sorting
- Lambda Function
- String Formatting
- enumerate()
"""

players = [
    ("Aria", 88, True),
    ("Kael", 95, False),
    ("Zane", 91, True),
    ("Mira", 76, True),
    ("Lyra", 99, True),
    ("Dax", 84, True)
]

active_players = [player for player in players if player[2]]

sorted_players = sorted(
    active_players,
    key=lambda player: player[1],
    reverse=True
)

top_players = sorted_players[:3]

result = [
    f"Rank {i}: {username} ({score})"
    for i, (username, score, status) in enumerate(top_players, 1)
]

print("Output:", result)
