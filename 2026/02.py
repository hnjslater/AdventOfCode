import sys
import argparse
import collections
import itertools
import heapq
import math

waypoints = dict()


def distance(curc: char, nxtc: char):
    cur, nxt = waypoints[curc], waypoints[nxtc]
    if cur == nxt:
        return len(waypoints)
    if cur < nxt:
        return nxt - cur
    elif cur > nxt:
        return len(waypoints) - cur + nxt


def main(args: argparse.Namespace) -> int:
    waypointslist = "roygbv"

    result = 0
    for i, c in enumerate(waypointslist):
        waypoints[c] = i

    result = 0
    with open(args.input, "r") as f:
        line = f.readline().strip()
    if args.part == 1:
        line = "r" + line
        for curc, nxtc in itertools.pairwise(line):
            result += distance(curc, nxtc)
    else:
        commands = collections.defaultdict(int)
        for c in line:
            commands[c] += 1
        curr = "r"
        while len(commands) > 0:
            max_dist = 0
            max_cmd = ""
            for k in commands:
                dist = distance(curr, k)
                if dist > max_dist:
                    max_dist = dist
                    max_cmd = k
            if commands[max_cmd] == 1:
                del commands[max_cmd]
            else:
                commands[max_cmd] -= 1
            curr = max_cmd
            result += max_dist

    print(result)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--part", type=int, default=1)
    parser.add_argument("--input", type=str, default="02.txt")
    parser.add_argument("--verbose", type=bool, default=False)
    sys.exit(main(parser.parse_args()))
