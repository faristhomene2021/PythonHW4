#Fenthon Aristhomene
#z23597968
#Question 2

from itertools import islice, filterfalse
from functools import reduce

m = 2**32
a = 22695477 
c = 1

def rnd_gen(x0, n):
    """yields the same numbers as RndSeq"""
    x = x0
    count = 0
    while n < 0 or count < n:
        x = (a * x + c) % m
        yield x
        count += 1

#part a: generator of random tuples (a, b) with 0 <= a <= b < m
print("Part A:")
def gen_rndtup(m):
    """forever yields (a, b) with 0 <= a <= b < m, from one rnd_gen(1, -1)"""
    g = rnd_gen(1, -1)
    while True:
        a = next(g) % m
        b = next(g) % m
        yield (min(a, b), max(a, b))

print(list(islice(gen_rndtup(10), 8)),"\n")

#part b: first 8 tuples from gen_rndtup(10) with a + b >= 6 (islice + filterfalse)
print("Part B:")
print(list(islice(filterfalse(lambda t: t[0] + t[1] < 6, gen_rndtup(10)), 8)), "\n")

#part c: first 8 pairs (a, b) in 0..100 with a <= b (for loop, genexps, zip)
print("Part C:")
g = ((a, b) for a, b in zip((x % 101 for x in rnd_gen(1, -1)),(y % 101 for y in rnd_gen(2, -1)))
    if a <= b) 
for t in islice(g, 8):
    print(t)
print()


#part d: first 10 random numbers in 0..100 divisible by 13 (map, filter, islice)
print("Part D:")
part_d = map(lambda x: x % 101, rnd_gen(1, -1))
print(list(islice(filter(lambda x: x % 13 == 0, part_d),10)),"\n")

#part e: component-wise sum of the first 10 tuples with a + b >= 5 (filter, islice, map, reduce)
print("Part E:")
part_e = list(islice(filter(lambda t: t[0] + t[1] >= 5, gen_rndtup(m=10)), 10))
print(reduce(lambda acc, t: tuple(map(lambda x, y: x + y, acc, t)), part_e, (0, 0)))