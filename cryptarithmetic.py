# Cryptarithmetic Solver using Backtracking (CSP)

from itertools import permutations

def solve():
    letters = 'SENDMORY'   # unique letters
    digits = range(10)

    # Try all permutations of digits for letters
    for perm in permutations(digits, len(letters)):
        assign = dict(zip(letters, perm))

        # Leading digits should not be zero
        if assign['S'] == 0 or assign['M'] == 0:
            continue

        # Convert words to numbers
        SEND = (assign['S']*1000 + assign['E']*100 +
                assign['N']*10 + assign['D'])

        MORE = (assign['M']*1000 + assign['O']*100 +
                assign['R']*10 + assign['E'])

        MONEY = (assign['M']*10000 + assign['O']*1000 +
                 assign['N']*100 + assign['E']*10 +
                 assign['Y'])

        # Check condition
        if SEND + MORE == MONEY:
            print("Solution Found:\n")
            for k in assign:
                print(k, "=", assign[k])

            print("\nSEND =", SEND)
            print("MORE =", MORE)
            print("MONEY =", MONEY)
            return

    print("No solution found")

# Run
solve()
