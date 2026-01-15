# PROBLEM 1: ARRANGING CLOTHES IN AN ALMIRAH (n shelves)

def arrange_almirah(n_shelves, clothes_list):

    # Step 1: Create separate lists based on usage frequency
    daily_use = []      # frequently used clothes
    weekly_use = []     # moderately used clothes
    rare_use = []       # rarely used clothes

    # Step 2: Categorize clothes
    for cloth in clothes_list:

        if cloth in ["casual", "innerwear", "school_wear"]:
            daily_use.append(cloth)

        elif cloth in ["formal", "gym_wear"]:
            weekly_use.append(cloth)

        else:
            rare_use.append(cloth)

    # Step 3: Create shelves dictionary
    shelves = {}
    for i in range(1, n_shelves + 1):
        shelves[i] = []

    # Step 4: Find the middle shelf (easy access)
    middle_shelf = (n_shelves // 2) + 1

    # Step 5: Place daily-use clothes in middle shelf
    shelves[middle_shelf] = daily_use

    # Step 6: Place weekly-use clothes near the middle shelf
    if middle_shelf - 1 >= 1:
        shelves[middle_shelf - 1] = weekly_use
    elif middle_shelf + 1 <= n_shelves:
        shelves[middle_shelf + 1] = weekly_use

    # Step 7: Place rare-use clothes in remaining shelves
    for shelf in shelves:
        if shelves[shelf] == []:
            shelves[shelf] = rare_use

    # Step 8: Display final arrangement
    print("\n FINAL ALMIRAH ARRANGEMENT:\n")
    for shelf in shelves:
        print(f"Shelf {shelf} → {shelves[shelf]}")

    return shelves