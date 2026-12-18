# Lesson 3 Drills

# Drill 1: Grade checker
# Write a function letter_grade(score) that returns:
#   "A" for 90 and above
#   "B" for 80-89
#   "C" for 70-79
#   "F" for anything below 70
# Test it with 95, 85, 72, and 50.

# scores = [95,85,72,50]
# def letter_grade(score):

#     if score >= 90:
#         return 'A'
#     elif score >= 80:
#         return 'B'
#     elif score >= 70:
#         return 'C'
#     else:
#         return 'F'
    
# for s in scores:
#     print(letter_grade(s))
    


# Drill 2: Safe shooting percentage
# Update the shooting_line function so a player with 0 attempts
# doesn't crash the program.
# Test it with: {"name": "Bench Guy", "made": 0, "attempted": 0}

# bench = {'name':'seth', 'shots_made':0, 'shots_attempted':0}
# starter = {'name':'stephen','shots_made':9, 'shots_attempted':15}
# def shooting_percentage(player):
#     if player['shots_attempted'] == 0:
#         percentage = 0.0
#     else:
#         percentage = (player['shots_made'] / player['shots_attempted']) * 100
#     return(f'{player['name']} made {player['shots_made']} of {player['shots_attempted']} shots({percentage}%')

# print(shooting_percentage(bench))
# print(shooting_percentage(starter))

# rookie = {'name':'kevin', 'shots_made':0, 'games':0}
# veteran = {'name':'jalen','shots_made':540, 'games':20}
# def ppg(player):
#     if player['games'] == 0:
#         ppg = 0.0
#     else:
#         ppg = player['shots_made']/ player['games']
#     return(f'{player['name']} made {player['shots_made']} in {player['games']} games and averaged {ppg} points per game')

# print(ppg(rookie))
# print(ppg(veteran))



# Drill 3: Find the top shooter
# Use a team list of player dictionaries.
# Loop through it and find the player with the highest shooting percentage.
# Print: Top shooter: Andre (60.0%)
# Hint: track two things as you loop - the best percentage so far
# AND the player who has it.

# team = [
#     {"name": "Marcus", "made": 9, "attempted": 18},
#     {"name": "Andre", "made": 12, "attempted": 20},
#     {"name": "Jay", "made": 5, "attempted": 10},
#     {"name": "Bench Guy", "made": 0, "attempted": 0},
# ]

# def shooting_pct(player):
#     if player['attempted'] == 0:
#         return 0.0
#     return (player['made'] / player['attempted']) * 100

# best_pct = 0 
# best_name = 0

# for player in team:
#     pct = shooting_pct(player)
#     if pct > best_pct:
#         best_pct = pct
#         best_name = player['name']
        
# print(f' top shooter: {best_name} ({best_pct}%)')




roster = [
    {"name": "Kevin", "points": 540, "games": 20},
    {"name": "Jalen", "points": 0, "games": 0},
    {"name": "Luka", "points": 870, "games": 29},
    {"name": "Tyrese", "points": 418, "games": 19},
]

def shooting_ppg(player):
    if player['games'] == 0:
        return 0.0
    return player['points'] / player['games']

best_ppg = 0
best_name = 0

for player in roster:
    ppg = shooting_ppg(player)
    if ppg > best_ppg:
        best_ppg = ppg
        best_name = player['name']
        
print(f' best ppg {best_name} {best_ppg}')
