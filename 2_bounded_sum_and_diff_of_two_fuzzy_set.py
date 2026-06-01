import re


def validate_fuzzy_sets(func: object) -> object:

    def wrapper(self, set1: str, set2: str):

        pattern: str = r'(\d*\.?\d+\s*)+'

        if re.fullmatch(pattern, set1) and re.fullmatch(pattern, set2):
            return func(self, set1, set2)

        return "Invalid input. Enter only numeric membership values."

    return wrapper


class FuzzyOperations:

    def __init__(self):
        pass

    @validate_fuzzy_sets
    def bounded_sum_difference(self, set1: str, set2: str):

        fuzzy_set1: list[float] = list(map(float, set1.split()))
        fuzzy_set2: list[float] = list(map(float, set2.split()))

        # Bounded Sum
        bounded_sum: list[float] = list()

        for i in range(len(fuzzy_set1)):

            bounded_sum.append(round(min(1.0, fuzzy_set1[i] + fuzzy_set2[i]), 4))

        a_subset_b: bool = True
        b_subset_a: bool = True

        for i in range(len(fuzzy_set1)):

            if fuzzy_set1[i] > fuzzy_set2[i]:
                a_subset_b = False

            if fuzzy_set2[i] > fuzzy_set1[i]:
                b_subset_a = False

        difference: list[float] = list()

        if a_subset_b:

            print("\nFuzzy Set A is a subset of Fuzzy Set B")

            for i in range(len(fuzzy_set1)):

                difference.append(round(max(0.0, fuzzy_set2[i] - fuzzy_set1[i]), 4))

        elif b_subset_a:

            print("\nFuzzy Set B is a subset of Fuzzy Set A")

            for i in range(len(fuzzy_set1)):

                difference.append(round(max(0.0, fuzzy_set1[i] - fuzzy_set2[i]), 4))

        else:

            return (bounded_sum, "Neither fuzzy set is a subset of the other.")

        return bounded_sum, difference


def get_number_of_elements() -> int:

    while True:

        try:

            n: int = int(input("Enter the number of elements in each fuzzy set: "))

            if n <= 0:
                print("Number of elements must be greater than 0.")
                continue

            return n

        except ValueError:
            print("Please enter a valid integer.")


def get_fuzzy_set(name: str, n: int) -> str:

    while True:

        try:

            values: str = input(f"Enter {n} membership values for Fuzzy Set {name}: ")

            nums: list[float] = list(map(float, values.split()))

            if len(nums) != n:

                print(f"Exactly {n} values are required.")
                continue

            valid: bool = True

            for num in nums:

                if not (0.0 <= num) or not (num <= 1.0):
                    valid = False
                    break

            if not valid:

                print("All membership values must be between 0.0 and 1.0.")
                continue

            return values

        except ValueError:

            print("Only numeric values are allowed.")


def main():

    n: int = get_number_of_elements()

    set1: str = get_fuzzy_set("A", n)

    set2: str = get_fuzzy_set("B", n)

    obj: FuzzyOperations = FuzzyOperations()

    result = obj.bounded_sum_difference(set1, set2)

    print("\nResults")

    print("Bounded Sum:", result[0])

    if re.fullmatch(r'\[.*\]', str(result[1])):
        print("Bounded Difference:", result[1])
    else:
        print(result[1])


if __name__ == "__main__":
    main()