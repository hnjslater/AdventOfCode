import sys
import argparse


def main(args: argparse.Namespace) -> int:

    result = 0
    forest = set()
    row = 0
    with open(args.input, "r") as f:
        for row, line in enumerate(f.readlines()):
            for col, char in enumerate(line.strip()):
                if char == "#":
                    forest.add((row, col))

    linecount = row

    if args.part == 1:
        for topleft in forest:
            row, col = topleft
            for side in range(1, linecount):
                if forest.issuperset(
                    {
                        (row, col + side),
                        (row + side, col + side),
                        (row + side, col),
                    }
                ):
                    result += 1
    else:
        for topleft in forest:
            row, col = topleft
            for side in range(1, linecount):
                for rot in range(0, side):
                    if forest.issuperset(
                        {
                            (row + rot, col + side - rot),
                            (row + side, col + side - (2 * rot)),
                            (row + side - rot, col - rot),
                        }
                    ):
                        result += 1

    print(result)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--part", type=int, default=1)
    parser.add_argument("--input", type=str, default="03.txt")
    parser.add_argument("--verbose", type=bool, default=False)
    sys.exit(main(parser.parse_args()))
