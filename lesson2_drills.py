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
scores = [85, 95, 82, 78, 90]
total = sum(scores)
Avg = sum(scores) / 5

for score in scores:
    print(score)
    print(Avg(score))
    

# Drill 3: Copy the shooting_line function from Lesson 1.
# Make a list of 3 player dictionaries.
# Use a loop to print a shooting line for every player.