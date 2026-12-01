n = 4
guess = input("Predict: how many items on the list of n=4? ")
points = list(range(1, n+1))
print("Your guess:", guess, "list=", points, "items=", len(points))
input("What happens to the list size as n grows?, please enter to run")
for size in [4,10,100,1000]:
    print(f"n={size:>5} list uses={size:>5} items in memory")