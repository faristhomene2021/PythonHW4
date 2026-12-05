#Fenthon Aristhomene
#z23597968
#Question 1

m = 2**32
a = 22695477 
c = 1

class RndSeq(object):
    """creates an iterator obj that returns a sequence of numbers, one at a time"""
    def __init__(self, x0, n):
        """ creates the seed and n which is how many numbers are in the sequence"""
        self.x = x0 
        self.n = n
        self.count = 0

    def __iter__(self):
        """returns the iterator itself"""
        return self
    
    def __next__(self):
        """moves to the next number, raises StopIteration after n numbers"""
        if self.n >= 0 and self.count >= self.n:
            raise StopIteration
        self.x = (a * self.x + c) % m
        self.count += 1
        return self.x

def rnd_gen(x0, n):
    """yields the same numbers as RndSeq"""
    x = x0
    count = 0
    while n < 0 or count < n:
        x = (a * x + c) % m
        yield x
        count += 1

def main():
    """Demonstrate RndSeq and rnd_gen."""
    print(list(RndSeq(2, 10)))
    print(list(rnd_gen(2, 10)))

if __name__ == "__main__":
    main()
