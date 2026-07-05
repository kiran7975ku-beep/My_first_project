"""Small Python project to classify numbers as even or odd."""

from typing import List


def classify_numbers(numbers: List[int]) -> dict:
    """Return separate lists for even and odd numbers."""
    return {
        "even": [n for n in numbers if n % 2 == 0],
        "odd": [n for n in numbers if n % 2 != 0],
    }


def parse_input(text: str) -> List[int]:
    """Convert a whitespace-separated string into a list of integers."""
    return [int(value) for value in text.strip().split() if value]


def main() -> None:
    print("Enter numbers separated by spaces:")
    try:
        user_input = input("Numbers: ")
        numbers = parse_input(user_input)
        if not numbers:
            print("No numbers entered. Please try again.")
            return

        result = classify_numbers(numbers)
        print("Even numbers:", " ".join(str(n) for n in result["even"]) or "None")
        print("Odd numbers:", " ".join(str(n) for n in result["odd"]) or "None")
    except ValueError:
        print("Invalid input. Please enter only integers separated by spaces.")


if __name__ == "__main__":
    main()
