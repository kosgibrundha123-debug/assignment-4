# Telangana Map Coloring (CSP)

districts = ['Hyderabad', 'Rangareddy', 'Medchal', 'Nalgonda', 'Warangal']

colors = ['Red', 'Green', 'Blue']

neighbors = {
    'Hyderabad': ['Rangareddy', 'Medchal'],
    'Rangareddy': ['Hyderabad', 'Medchal', 'Nalgonda'],
    'Medchal': ['Hyderabad', 'Rangareddy'],
    'Nalgonda': ['Rangareddy', 'Warangal'],
    'Warangal': ['Nalgonda']
}

def is_valid(district, color, assignment):
    for neighbor in neighbors[district]:
        if neighbor in assignment and assignment[neighbor] == color:
            return False
    return True

def backtrack(assignment):
    if len(assignment) == len(districts):
        return assignment

    for district in districts:
        if district not in assignment:
            for color in colors:
                if is_valid(district, color, assignment):
                    assignment[district] = color
                    result = backtrack(assignment)
                    if result:
                        return result
                    del assignment[district]
            return None

solution = backtrack({})

print("\nTelangana Map Coloring Solution:")
for district in solution:
    print(district, "=", solution[district])
