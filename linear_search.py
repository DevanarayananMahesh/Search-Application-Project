def linear_search(records, target_id):
    for item in records:
        if int(item["id"]) == target_id:
            return item
    return None