from argparse import ArgumentParser
from collections import Counter

NAMES = 'Tom Mia Sam Lea Nia'
DAYS = ('Sat', 'Sun', 'Mon')


def joined(f):
    def g(*args, **kwargs):
        return '\n'.join(f(*args, **kwargs))

    return g


def load():
    return sorted(NAMES.split())


def turns(p):
    while True:
        for x in p:
            yield x


@joined
def week(n, q):
    out = ['week %d' % n]
    for d in DAYS:
        a, b = next(q), next(q)
        out.append(f'  {d}: {a} cooks, {b} shops')
    return out


def main():
    ap = ArgumentParser(description='who cooks and who shops at the weekend')
    ap.add_argument('weeks', nargs='?', type=int, default=2)
    ap.add_argument('--count', action='store_true')
    args = ap.parse_args()
    people = load()
    q = turns(people)
    if args.count:
        c = Counter(next(q) for _ in range(args.weeks * len(DAYS) * 2))
        for x, k in sorted(c.items(), key=lambda t: t[1], reverse=True):
            match k:
                case 1:
                    print(f'{x}: 1 duty')
                case _:
                    print(f'{x}: {k} duties')
    else:
        for n in range(1, args.weeks + 1):
            print(week(n, q))


if __name__ == '__main__':
    main()
