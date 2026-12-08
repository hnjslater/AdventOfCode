import sys
import argparse
import collections
import statistics
import re
import z3
from z3 import Int, Real, Solver, Optimize, sat


points = dict()


class vardict(collections.defaultdict):
    def __missing__(self, key):
        self[key] = Real(key)
        return self[key]


def main(args: argparse.Namespace) -> int:

    result = 0
    solver = Solver()
    variables = vardict()

    with open(args.input, "r") as f:
        for line in f.readlines():
            m = re.search("([A-Z]+) is at ([0-9]+),([0-9]+)", line.strip())
            if m:
                point, x, y = m.groups()
                solver.add(variables[f"{point}x"] == int(x))
                solver.add(variables[f"{point}y"] == int(y))
                continue
            m = re.search(
                "([A-Z]+) is ([-+0-9]+),([-+0-9]+) from ([A-Z]+)", line.strip()
            )
            if m:
                point, x, y, other_point = m.groups()
                solver.add(variables[f"{other_point}x"] + int(x) == variables[f"{point}x"])
                solver.add(variables[f"{other_point}y"] + int(y) == variables[f"{point}y"])
                continue
            m = re.search("([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line.strip())
            if m:
                point, pointa, pointb = m.groups()
                solver.add(variables[f"{point}x"] == ( variables[f"{pointa}x"] + variables[f"{pointb}x"] ) / 2)
                solver.add(variables[f"{point}y"] == ( variables[f"{pointa}y"] + variables[f"{pointb}y"] ) / 2)
                continue
            print("ERR", line.strip())

    if solver.check() == sat:
        model = solver.model()
        if args.part == 1:
            shovelx = model[variables["SHOVELx"]].as_long()
            shovely = model[variables["SHOVELy"]].as_long()
            print(f"{shovelx},{shovely}")
        else:
            shovelx = model[variables["Xx"]].as_long()
            shovely = model[variables["Xy"]].as_long()
            print(f"{shovelx},{shovely}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--part", type=int, default=1)
    parser.add_argument("--input", type=str, default="07.txt")
    parser.add_argument("--verbose", type=bool, default=False)
    sys.exit(main(parser.parse_args()))
