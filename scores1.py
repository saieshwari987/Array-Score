import sys

def calculate_sum(scores):
    """calculate sum of given scores."""
    return sum(scores)

def calculate_average(scores):
    """calculate average of given scores."""
    if len(scores) == 0:
        return 0
    return sum(scores) / len(scores)

def calculate_max(scores):
    """return maximum score."""
    return max(scores)

def calculate_min(scores):
    """return minimum score."""
    return min(scores)

if __name__ == "__main__":
    print("=== Array Scores Processor (main + ABC branch) ===")
    try:
        # Case 1: CLI arguments passed (for Jenkins)
        if len(sys.argv) > 1:
            scores = []
            for x in sys.argv[1:]:
                scores.append(int(x))   # convert to integer only

        # Case 2: Console input
        else:
            raw_input_value = input("Enter integer scores: ")
            parts = raw_input_value.split()
            scores = []
            for x in parts:
                scores.append(int(x))   # convert to integer only

        print("\n=== Program Parameters ===")
        print("Scores entered:", scores)

        total = calculate_sum(scores)
        avg = calculate_average(scores)
        maximum = calculate_max(scores)
        minimum = calculate_min(scores)

        print(f"\nSum of scores    : {total}")
        print(f"Average of scores: {avg:.2f}")
        print(f"Maximum score    : {maximum}")
        print(f"Minimum score    : {minimum}")

    except ValueError:
        print("Invalid input! Please enter only integers.")
