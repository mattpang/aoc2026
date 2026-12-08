from math import isqrt

seed = "abcde"
start = 60
length = 8

seed = "wsgmctdp"
start = 1568
length = 16


def calc(seed, start, length):
    pw = seed
    pos = 0

    while True:
        sub = pos + 1

        pw += pw[pos : pos + sub][::-1]

        # print(pos, pw[pos : pos + sub], pw)
        pos += 1
        if len(pw) > (start + length):
            return pw[start - 1 : start + length - 1]


if seed == 'abcde':
    ans = calc(seed, start, length)
    assert ans == "dceacbed"

print(calc(seed, start, length))

def num_calc(seed,start,length):
    # have to find a modulo way of doing the above because its too long for loops
    first = 100000000000000 + start - 1 
    result = []

    for i in range(first, first + length):
        while i >= len(seed):
            offset = i - len(seed)
            # this bit comes from triangle numbers wiki: https://en.wikipedia.org/wiki/Triangular_number#Triangular_roots_and_tests_for_triangular_numbers
            pos = (isqrt(8 * offset + 1) - 1) // 2
            next_start = pos * (pos + 1) // 2
            offset = offset - next_start
            i = 2 * pos - offset

        result.append(seed[i])

    return "".join(result)


if seed == 'abcde':
    # ans = calc(seed, start, length)
    # assert ans == "dceacbed"
    ans = num_calc(seed, start, length)
    assert ans == "edebcaac"

print(num_calc(seed, start, length))