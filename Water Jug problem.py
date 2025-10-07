def water_jug_problem(m, n, d):
    """
    m = capacity of jug1
    n = capacity of jug2
    d = target amount to measure
    """

    # To keep track of states and avoid infinite loop
    visited = set()

    # Initial state
    jug1, jug2 = 0, 0

    print(f"Initial State: ({jug1}, {jug2})")

    while (jug1 != d and jug2 != d):
        # If this state is already visited, break (no solution)
        if (jug1, jug2) in visited:
            print("No solution possible!")
            return
        visited.add((jug1, jug2))

        # Step 3: Fill either jug if empty
        if jug1 == 0:
            jug1 = m
            print(f"Fill Jug1 -> ({jug1}, {jug2})")
        elif jug2 == n:
            jug2 = 0
            print(f"Empty Jug2 -> ({jug1}, {jug2})")
        else:
            # Step 4: Pour Jug1 -> Jug2
            transfer = min(jug1, n - jug2)
            jug1 -= transfer
            jug2 += transfer
            print(f"Pour Jug1 -> Jug2: ({jug1}, {jug2})")

    print("Target achieved!")
    print(f"Final State: ({jug1}, {jug2})")


# Example Usage
if __name__ == "__main__":
    m = 4   # capacity of jug1
    n = 3   # capacity of jug2
    d = 2   # target amount

    water_jug_problem(m, n, d)
