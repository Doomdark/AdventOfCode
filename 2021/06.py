from collections import defaultdict
import copy

lines = open('06.in').read()

fish = defaultdict(int)

ll = [int(x) for x in lines.split(',')]
for lll in ll:
    fish[lll] += 1

def count_fish(days):
    _fish = copy.deepcopy(fish)
    for _ in range(days):
        newfish = defaultdict(int)
        for k,v in sorted(_fish.items()):
            if k == 0:
                newfish[8] += v
                newfish[6] += v
            else:
                newfish[k-1] += v
        _fish = newfish
    return _fish

print('Part 1:', sum([v for v in count_fish(80).values()]) )
print('Part 2:', sum([v for v in count_fish(256).values()]) )
