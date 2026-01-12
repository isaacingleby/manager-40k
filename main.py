from argparse import ArgumentParser
from random import randint


def roll_d6():
    return randint(1, 6)


def roll_dice(num_dice: int) -> list[int]:
    return [roll_d6() for _ in range(num_dice)]


class DiceManager:
    def __init__(self, num_rolls: int, reroll: bool = False):
        self.num_rolls = num_rolls
        self.reroll = reroll
        self.results: list[int] = []

    def __str__(self) -> str:
        return f"Rolls: {self.num_rolls}"

    def roll(self) -> list[int]:
        self.results = roll_dice(self.num_rolls)
        return self.results

    def get_results(self) -> list[int]:
        print(f"Rolling {self.num_rolls} dice...")
        print(f"Results: {self.results}")

        print("Critical Hits (6s)    :", self.results.count(6))
        print("Rolls of five (5s)    :", self.results.count(5))
        print("Rolls of four (4s)    :", self.results.count(4))
        print("Rolls of three (3s)   :", self.results.count(3))
        print("Rolls of two (2s)     :", self.results.count(2))
        print("Outright Failures (1s):", self.results.count(1))

        if self.reroll:
            num_rolls_less_than_six = sum(1 for result in self.results if result < 6)
            print(f"Rerolling {num_rolls_less_than_six} hits less than 6 (once)...")

            rerolled_results = self.results  # make a copy to modify
            for index, original_result in enumerate(self.results):
                if original_result == 6:
                    continue  # Skip rerolling if it's already a 6

                new_result = roll_d6()
                if new_result > original_result:  # Only accept the reroll if it's higer
                    print(f"Rerolled {original_result} -> {new_result}")
                    rerolled_results[index] = new_result

            self.results = rerolled_results  # Update the results with rerolled values
            print(f"Rerolled Results: {self.results}")

            print("Critical Hits (6s)    :", self.results.count(6))
            print("Rolls of five (5s)    :", self.results.count(5))
            print("Rolls of four (4s)    :", self.results.count(4))
            print("Rolls of three (3s)   :", self.results.count(3))
            print("Rolls of two (2s)     :", self.results.count(2))
            print("Outright Failures (1s):", self.results.count(1))

        return self.results


if __name__ == "__main__":
    parser = ArgumentParser(description="Roll a number of six-sided dice.")
    parser.add_argument("num_rolls", type=int, help="Number of dice to roll")
    parser.add_argument(
        "reroll", type=bool, nargs="?", default=False, help="Whether to reroll hits less than 6"
    )
    args = parser.parse_args()

    manager = DiceManager(args.num_rolls, args.reroll)
    manager.roll()
    manager.get_results()
