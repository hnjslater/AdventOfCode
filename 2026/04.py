import sys
import argparse


def main(args: argparse.Namespace) -> int:

    result = 0
    with open(args.input, "r") as f:
        if args.part == 1:
            lines = f.readlines()
        else:
            lines = ["".join(line.strip() for line in f.readlines())]

        for line in lines:
            line = line.strip()
            found = False
            for i in range(1, len(line) + 1):
                match = True
                pattern = list("?" * i)
                for j, c in enumerate(line):
                    patternc = pattern[j % len(pattern)]
                    if patternc != c:
                        if patternc == "?":
                            pattern[j % len(pattern)] = c
                        elif c != "?":
                            match = False
                            break
                if match:
                    result += i
                    break

    print(result)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--part", type=int, default=1)
    parser.add_argument("--input", type=str, default="04.txt")
    parser.add_argument("--verbose", type=bool, default=False)
    sys.exit(main(parser.parse_args()))
