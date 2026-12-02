import csv
from linear_search import linear_search
from binary_search import sort_list, binary_search

inventory = []

with open('Robotics_Inventory.csv', mode='r', newline='', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    for row in reader:
        inventory.append(row)

def main():
    print("============ WELCOME TO THE INVENTORY ============\n")
    
    # Pre-sort once outside the loop so you don't re-sort on every binary search
    sorted_list = sort_list(inventory)

    while True:
        # 1. Get and validate the item ID first
        while True:
            raw_id = input("Enter an item's ID to retrieve its records (or 'q' to quit): ").strip()
            if raw_id.lower() == 'q':
                return
            if raw_id.isdigit():
                item_id = int(raw_id)
                break
            print("Invalid input. Please enter a numeric ID.")

        # 2. Get and validate search type as strings ("1" or "2") to avoid ValueError crashes
        retrieval_type = input(
            "\nDo you wish to implement:\n"
            "1) Linear search\n"
            "2) Binary search\n\n"
            "Choose (1 or 2): "
        ).strip()

        while retrieval_type not in ["1", "2"]:
            retrieval_type = input("Please choose '1' or '2': ").strip()

        # 3. Perform the chosen search
        if retrieval_type == "1":
            result = linear_search(inventory, item_id)
        else:
            result = binary_search(sorted_list, item_id)

        # 4. Display the result
        if result is None:
            print("The ID does not match the IDs of any item in our inventory.\n")
        else:
            print(f"Record found: {result}\n")

if __name__ == "__main__":
    main()