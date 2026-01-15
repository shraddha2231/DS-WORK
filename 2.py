# PROBLEM 2: ARRANGING CLOTHES IN A LUGGAGE BAG

def arrange_luggage(total_space, items_list):

    # Step 1: Create separate lists based on type and priority
    daily_clothes = []       # clothes needed daily
    special_clothes = []     # formal / event clothes
    accessories = []         # small items like belt, socks
    delicate_clothes = []   # clothes that need protection

    # Step 2: Categorize items
    for item in items_list:

        if item in ["tshirt", "jeans", "night_wear", "casual"]:
            daily_clothes.append(item)

        elif item in ["formal", "party_wear"]:
            special_clothes.append(item)

        elif item in ["watch", "belt", "socks", "cap"]:
            accessories.append(item)

        else:
            delicate_clothes.append(item)

    # Step 3: Create luggage sections
    luggage = {
        "bottom_section": [],   # heavy items
        "middle_section": [],   # regular clothes
        "top_section": [],      # frequently needed items
        "side_pouch": []        # accessories
    }

    # Step 4: Place heavy and delicate clothes at the bottom
    luggage["bottom_section"] = special_clothes + delicate_clothes

    # Step 5: Place daily clothes in the middle section
    luggage["middle_section"] = daily_clothes

    # Step 6: Place accessories in side pouch
    luggage["side_pouch"] = accessories

    # Step 7: Keep one set of daily clothes at top for easy access
    if daily_clothes:
        luggage["top_section"].append(daily_clothes[0])

    # Step 8: Display final luggage arrangement
    print("\n🧳 FINAL LUGGAGE ARRANGEMENT:\n")
    for section in luggage:
        print(section, "→", luggage[section])

    return luggage
