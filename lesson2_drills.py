# Lesson 2 Drills

# Drill 1: Make a list of 5 favorite NBA players.
# Use a loop to print "Player: [name]" for each.
# Then print how many players are in the list using len().

#players = ['Lebron James', 'Stephen Curry', 'John Wall', 'Bradley beal', 'Chris Paul']


#for player in players:
#    print(f'player: {player}')
#print(f'There are {len(players)} players')
    

# Drill 2: Make a list of 5 test scores.
# Use a loop with a running total to add them up.
# After the loop, calculate and print the average.

#points = [24,31,18,27,22,34]
#total = 0

#for point in points:
#    total = total + point
#ppg = total / len(points)
#print(f'total = {total}')
#print(f'points per game is {ppg}')
    
    
    

# Drill 3: Copy the shooting_line function from Lesson 1.
# Make a list of 3 player dictionaries.
# Use a loop to print a shooting line for every player.

#def shooting_line(player):
#    percentage = (player['made'] / player['attempted']) * 100
#   return f"{player['name']} made {player['made']} of {player['attempted']} shots ({percentage}%)"

#team = [
#    {"name": "lebron", "made": 9, "attempted": 18},
#    {"name": "stephen", "made": 12, "attempted": 20},
#    {"name": "kyrie", "made": 5, "attempted": 10},
#]


#for player in team:
#   print(shooting_line(player))


def three_point_line(shooter):
    percentage = (shooter['threes_made'] / shooter['threes_attempted']) * 100
    return f"{shooter['name']} made {shooter['threes_made']} of {shooter['threes_attempted']} threes ({percentage}%)"


team = [
    {'name':'lebron','threes_made':32,'threes_attempted':50},
    {'name':'stephen','threes_made':40,'threes_attempted':40},
    {'name':'shaq','threes_made':2,'threes_attempted':10},
]

for shooter in team:
    print(three_point_line(shooter))