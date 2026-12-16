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
points = [24,31,18,27,22,34]
total = 0

for point in points:
    total = total + point
ppg = total / len(points)
print(f'total = {total}')
print(f'points per game is {ppg}')
    
    
    

# Drill 3: Copy the shooting_line function from Lesson 1.
# Make a list of 3 player dictionaries.
# Use a loop to print a shooting line for every player.