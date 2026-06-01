import re


def validate_fuzzy_set(func: object) -> object:

    def wrapper(self, fuzzy_set: str, m: int):

        pattern: str = r'(\d*\.?\d+\s*)+'

        if re.fullmatch(pattern, fuzzy_set):
            return func(self, fuzzy_set, m)

        return "Invalid fuzzy set input."

    return wrapper


class FuzzyPower:

    def __init__(self):
        pass

    @validate_fuzzy_set
    def mth_power(self, fuzzy_set: str, m: int) -> list[float]:

        values: list[float] = list(map(float, fuzzy_set.split()))

        result: list[float] = list()

        for i in range(len(values)):

            result.append(round(values[i] ** m, 4))

        return result


def get_number_of_elements() -> int:

    while True:

        try:

            n: int = int(input("Enter the number of elements in the fuzzy set: "))

            if n <= 0:
                print("Number of elements must be greater than 0.")
                continue

            return n

        except ValueError:
            print("Please enter a valid integer.")


def get_fuzzy_set(n: int) -> str:

    while True:

        try:

            values: str = input(f"Enter {n} membership values: ")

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


def get_power() -> int:

    while True:

        try:

            m: int = int(input("Enter the value of m: "))

            if m <= 0:
                print("m must be a positive integer.")
                continue

            return m

        except ValueError:
            print("Please enter a valid integer.")


def main():

    n: int = get_number_of_elements()

    fuzzy_set: str = get_fuzzy_set(n)

    m: int = get_power()

    obj: FuzzyPower = FuzzyPower()

    result: list[float] = obj.mth_power(fuzzy_set, m)

    print(f"\nFuzzy Set raised to power {m}:", result)


if __name__ == "__main__":
    main()