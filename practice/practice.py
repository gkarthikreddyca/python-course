def total(*numbers):
    print(numbers[1])
    return sum(numbers)

print(f"Sum : {total(2,5)}")


users = [
    {"name": "Ravi", "city": "Pune", "active": True},
    {"name": "Anu", "city": "Pune", "active": False},
    {"name": "Bob", "city": "Delhi", "active": True},
]

def find(people, **criteria):
    result = []
    for p in people:
        if all(p.get(k) == v for k, v in criteria.items()):
            result.append(p["name"])
    return result

find(users, city="Pune")                 # ['Ravi', 'Anu']
find(users, city="Pune", active=True)    # ['Ravi']
find(users, active=True)                 # ['Ravi', 'Bob']

def check(people, **criteria):
    matches = True
    result = []
    for p in people:
        for k, v in criteria.items():
            if p.get(k) != v:
                matches = False
                break
        if matches:
            result.append(p["name"])
    return result

print(check(users, city="Pune") )


def make_order(item, **options):
    print(f"{item} {options}")

make_order("pizza", size="1", bread="flat")

def fin1(people, **criteria):
    result = []
    for p in people:
        if all(p.get(k) == v for k,v in criteria.items()):
            result.append(p.get("name"))
    return result

print(fin1(users, city="Pune", active=True) )

triple = lambda x: x* 3
print(triple(3))

