KB = {
    ("American", "Robert"),
    ("Missile", "T1"),
    ("Owns", "A", "T1"),
    ("Enemy", "A", "America")
}

rules = [
    (
        [("Missile", "T1")],
        ("Weapon", "T1")
    ),

    (
        [("Missile", "T1"), ("Owns", "A", "T1")],
        ("Sells", "Robert", "T1", "A")
    ),

    (
        [("Enemy", "A", "America")],
        ("Hostile", "A")
    ),

    (
        [
            ("American", "Robert"),
            ("Weapon", "T1"),
            ("Sells", "Robert", "T1", "A"),
            ("Hostile", "A")
        ],
        ("Criminal", "Robert")
    )
]

def forward_chaining(KB, rules):

    while True:
        new_facts = []

        for conditions, conclusion in rules:

            if all(condition in KB for condition in conditions):

                if conclusion not in KB:
                    new_facts.append(conclusion)

        if not new_facts:
            break

        for fact in new_facts:
            KB.add(fact)
            print("Derived:", fact)

    return KB


result = forward_chaining(KB, rules)

print("\nFinal Knowledge Base:")

