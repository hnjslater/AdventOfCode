import sys
import argparse
import collections
import itertools
import heapq
import math


def main(args: argparse.Namespace) -> int:
    counts = collections.defaultdict(int)
    with open(args.input, "r") as f:
        result = 0
        for line in f.readlines():
            line = line.strip()
            counts[int(line)] += 1

    if args.part == 1:
        algo = heapq.nlargest
    else:
        algo = heapq.nsmallest
    things = algo(3, counts.items(), lambda x: x[1])
    print(math.prod(x[0] for x in things))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--part", type=int, default=1)
    parser.add_argument("--input", type=str, default="01.txt")
    parser.add_argument("--verbose", type=bool, default=False)
    sys.exit(main(parser.parse_args()))
