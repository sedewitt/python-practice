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

rookie = {'name':'kevin', 'shots_made':0, 'games':0}
veteran = {'name':'jalen','shots_made':540, 'games':20}
def ppg(player):
    if player['games'] == 0:
        ppg = 0.0
    else:
        ppg = player['shots_made']/ player['games']
    return(f'{player['name']} made {player['shots_made']} in {player['games']} games and averaged {ppg} points per game')

print(ppg(rookie))
print(ppg(veteran))



# Drill 3: Find the top shooter
# Use a team list of player dictionaries.
# Loop through it and find the player with the highest shooting percentage.
# Print: Top shooter: Andre (60.0%)
# Hint: track two things as you loop - the best percentage so far
# AND the player who has it.