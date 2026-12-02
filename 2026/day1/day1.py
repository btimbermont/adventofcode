import math

if __name__ == '__main__':
    item_ids = []
    with open('input.txt') as f:
        for line in f:
            item_ids.append(int(line.strip()))
    print('part 1')
    counts = dict()
    for item_id in item_ids:
        if item_id not in counts:
            counts[item_id] = 1
        else:
            counts[item_id] += 1
    top_three = sorted(counts.items(), key=lambda x: x[1], reverse=True)[:3]
    print(f'Top three item ids: {top_three}, product: {math.prod([a for a,v in top_three])}')

    print('part 2')
    bottom_three = sorted(counts.items(), key=lambda x: x[1])[:3]
    print(f'Bottom three item ids: {bottom_three}, product: {math.prod([a for a, v in bottom_three])}')