def sort_list(records):
    sorted_records = records.copy()
    n = len(sorted_records)

    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            # Cast to int() so "20" comes before "100"
            if int(sorted_records[j]["id"]) > int(sorted_records[j + 1]["id"]):
                sorted_records[j], sorted_records[j + 1] = sorted_records[j + 1], sorted_records[j]
                swapped = True
        if not swapped:
            break

    return sorted_records


def binary_search(sorted_records, target_id):
    low = 0
    high = len(sorted_records) - 1
    target_id = int(target_id)

    while low <= high:
        mid = (low + high) // 2
        current_id = int(sorted_records[mid]["id"])

        if current_id == target_id:
            return sorted_records[mid]
        elif current_id < target_id:
            low = mid + 1
        else:
            high = mid - 1

    return None