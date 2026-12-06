import sys
import argparse
import itertools
import functools

buttons = list()


def apply(val: int, op: string) -> int:
    if op.startswith("*"):
        return val * int(op.strip("*"))
    elif op.startswith("/"):
        return val // int(op.strip("/"))
    elif op == "bksp":
        return val // 10
    elif op == "oct":
        return int(oct(val)[2:])
    elif "->" in op:
        needle, haystack = op.split("->")
        return int(str(val).replace(needle, haystack))
    else:
        return int(str(val) + op)


def main(args: argparse.Namespace) -> int:
    global buttons

    result = 0
    results = set()
    with open(args.input, "r") as f:
        buttons = [x.strip("[]") for x in f.readline().strip().split(" ")]

    if args.part == 1:
        for i in range(0, 4):
            for ops in itertools.product(buttons, repeat=i):
                val = 0
                for op in ops:
                    val = apply(val, op)
                if val not in results:
                    result += val
                    results.add(val)
    else:
        todo = [0]
        while len(todo) > 0:
            val, todo = todo[0], todo[1:]
            results.add(val)
            for button in buttons:
                new = apply(val, button)
                if new <= 9999 and new not in results:
                    todo.append(new)

    print(sum(results))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--part", type=int, default=1)
    parser.add_argument("--input", type=str, default="05.txt")
    parser.add_argument("--verbose", type=bool, default=False)
    sys.exit(main(parser.parse_args()))
