import sys

def calculate_fine(violation):
    if violation == "No Helmet":
        return 500
    elif violation == "Signal Jumping":
        return 1000
    elif violation == "Over Speeding":
        return 1500
    else:
        return 0

if __name__ == "__main__":
    vehicle = sys.argv[1]
    violation = sys.argv[2]

    fine = calculate_fine(violation)

    print("Vehicle Registration Number:", vehicle)
    print("Violation Type:", violation)
    print("Total Fine Amount:", fine)
