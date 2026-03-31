# Australia Map Coloring using CSP (Backtracking)

# Variables (states)
states = ['WA', 'NT', 'SA', 'Q', 'NSW', 'V', 'T']

# Colors
colors = ['Red', 'Green', 'Blue']

# Adjacency (constraints)
neighbors = {
    'WA': ['NT', 'SA'],
    'NT': ['WA', 'SA', 'Q'],
    'SA': ['WA', 'NT', 'Q', 'NSW', 'V'],
    'Q': ['NT', 'SA', 'NSW'],
    'NSW': ['Q', 'SA', 'V'],
    'V': ['SA', 'NSW'],
    'T': []  # Tasmania has no neighbors
}

# Function to check if assignment is valid
def is_valid(state, color, assignment):
    for neighbor in neighbors[state]:
        if neighbor in assignment and assignment[neighbor] == color:
            return False
    return True

# Backtracking function
def backtrack(assignment):
    if len(assignment) == len(states):
        return assignment

    # Select unassigned state
    for state in states:
        if state not in assignment:
            for color in colors:
                if is_valid(state, color, assignment):
                    assignment[state] = color
                    result = backtrack(assignment)
                    if result:
                        return result
                    del assignment[state]
            return None

# Solve
solution = backtrack({})

# Print solution
print("Australia Map Coloring Solution:")
for state in solution:
    print(state, "=", solution[state])
