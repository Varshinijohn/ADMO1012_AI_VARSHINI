# CSP: Map Coloring Problem
# Aim: Assign colors to regions so that no adjacent regions have the same color

# Variables (regions)
variables = ['WA', 'NT', 'SA', 'Q', 'NSW', 'V', 'T']

# Domains (colors)
domains = {}
colors = ['Red', 'Green', 'Blue']
for var in variables:
    domains[var] = colors.copy()

# Constraints (adjacent regions cannot have same color)
constraints = {
    'WA': ['NT', 'SA'],
    'NT': ['WA', 'SA', 'Q'],
    'SA': ['WA', 'NT', 'Q', 'NSW', 'V'],
    'Q': ['NT', 'SA', 'NSW'],
    'NSW': ['SA', 'Q', 'V'],
    'V': ['SA', 'NSW'],
    'T': []
}

# Check if assignment is consistent
def is_consistent(var, value, assignment):
    for neighbor in constraints[var]:
        if neighbor in assignment and assignment[neighbor] == value:
            return False
    return True

# Backtracking Search
def backtrack(assignment):
    if len(assignment) == len(variables):
        return assignment  # All variables assigned

    # Select unassigned variable
    unassigned = [v for v in variables if v not in assignment]
    var = unassigned[0]

    for value in domains[var]:
        if is_consistent(var, value, assignment):
            assignment[var] = value
            result = backtrack(assignment)
            if result:
                return result
            del assignment[var]  # backtrack

    return None  # No valid assignment

# Solve CSP
solution = backtrack({})
print("Solution for Map Coloring CSP:")
print(solution)
