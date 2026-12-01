from math import prod

with open("input.txt") as f:
    ids = map(int, f.read().splitlines())

freq: dict[int, int] = {}
rfreq: dict[int, list[int]] = {}

for i in ids:
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1

    f = freq[i]
    if f in rfreq:
        rfreq[f].append(i)
    else:
        rfreq[f] = [i]

    if f != 1:
        rfreq[f - 1].remove(i)

freqs_r = (*rfreq.keys(),)[::-1]

result = 1
left = 3
for f in freqs_r:
    if len(rfreq[f]) and left > 0:
        result *= prod(rfreq[f][:left])
        left -= len(rfreq[f])

print(result)
