def stats_numbers(numbers):
    if not numbers:
        return None
    total = sum(numbers)
    return min(numbers), max(numbers), total, total / len(numbers)


def unique_preserve_order(items):
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def tuple_to_upper(words):
    return tuple(w.upper() for w in words)


def inventory_from_pairs(pairs):
    return {item: qty for item, qty in pairs}


def update_inventory(inventory, item, qty):
    inventory[item] = inventory.get(item, 0) + qty
    return inventory


def sorted_by_quantity(inventory):
    return sorted(inventory.items(), key=lambda x: x[1], reverse=True)


def unique_words(text):
    words = text.split()
    return set(words)


def set_intersection(a, b):
    return set(a).intersection(b)


def set_difference(a, b):
    return set(a).difference(b)


def remove_duplicates(items):
    return list(set(items))


if __name__ == "__main__":
    data = [1, 2, 2, 3, 4]
    print("Stats:", stats_numbers(data))
    print("Unique list:", unique_preserve_order(data))
    print("Tuple upper:", tuple_to_upper(("apple", "banana")))

    inv = inventory_from_pairs([("apple", 10), ("banana", 5)])
    update_inventory(inv, "apple", 5)
    update_inventory(inv, "orange", 12)
    print("Inventory sorted:", sorted_by_quantity(inv))

    text = "data structures are fun, data is powerful"
    print("Unique words:", unique_words(text))
    print("Intersection:", set_intersection([1, 2, 3], [2, 3, 4]))
    print("Difference:", set_difference([1, 2, 3], [2, 3, 4]))
    print("Removed duplicates:", remove_duplicates([1, 2, 2, 3]))
