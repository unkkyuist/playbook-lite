import sys

from .rates import shipping_cost


def main(argv=None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 3:
        print("usage: python -m shipcalc <subtotal> <zone> <weight_kg>", file=sys.stderr)
        return 2
    subtotal, zone, weight = float(args[0]), args[1], float(args[2])
    print(f"{shipping_cost(subtotal, zone, weight):.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
