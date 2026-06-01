import re


def validate_fuzzy_sets(func: object) -> object:

    def wrapper(self, set1: str, set2: str):

        pattern: str = r'(\d*\.?\d+\s*)+'

        if re.fullmatch(pattern, set1) and re.fullmatch(pattern, set2):
            return func(self, set1, set2)

        return "Invalid input. Enter only numeric membership values."

    return wrapper


class AlgebraicSum:

    def __init__(self):
        pass

    @validate_fuzzy_sets
    def probabilistic_sum(self, set1: str, set2: str) -> list[float]:

        fuzzy_set1: list[float] = list(map(float, set1.split()))

        fuzzy_set2: list[float] = list(map(float, set2.split()))

        result: list[float] = list()

        for i in range(len(fuzzy_set1)):

            value: float = round(fuzzy_set1[i] + fuzzy_set2[i] - (fuzzy_set1[i] * fuzzy_set2[i]), 4)

            result.append(value)

        return result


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

    obj: AlgebraicSum = AlgebraicSum()

    result: list[float] = obj.probabilistic_sum(set1, set2)

    print("\nAlgebraic / Probabilistic Sum:", result)


if __name__ == "__main__":
    main()