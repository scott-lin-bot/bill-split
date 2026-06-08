def split_bill(total, num_people, tip_percent=0):
    tip = total * (tip_percent / 100)
    grand_total = total + tip
    per_person = grand_total / num_people
    return round(per_person, 2)


def split_itemized(items, people):
    # items: dict of {person: [amounts]}
    # people: list of all people splitting shared items
    totals = {person: 0.0 for person in people}
    for person, amounts in items.items():
        totals[person] = totals.get(person, 0) + sum(amounts)
    return {p: round(v, 2) for p, v in totals.items()}


if __name__ == "__main__":
    total = float(input("Enter bill total: $"))
    num_people = int(input("Number of people: "))
    tip = float(input("Tip percentage (e.g. 18): "))
    amount = split_bill(total, num_people, tip)
    print(f"Each person owes: ${amount}")
