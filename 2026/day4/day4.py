from typing import Optional


def try_length(barcode: str, length: int) -> Optional[str]:
    pattern = ['?' for _ in range(length)]
    for index, color in enumerate(barcode):
        if color == '?':
            continue
        if pattern[index%length] == '?':
            pattern[index % length] = color
        else:
            if pattern[index%length] != color:
                return None
    return pattern

if __name__ == '__main__':
    with open('input.txt') as f:
        barcodes = [l.strip() for l in f.readlines()]
    print('part 1')
    sum = 0
    for barcode in barcodes:
        solution = None
        for i in range(1, len(barcode)+1):
            solution = try_length(barcode, i)
            if solution:
                print(f'solution for {barcode}: {solution}')
                break
        if not solution:
            raise ValueError(f'solution for {barcode}: None')
        sum += len(solution)
    print(f'solution part 1: {sum}')

    print('part 2')
    giga_barcode = ''.join(barcodes)
    for i in range(1, len(giga_barcode) + 1):
        solution = try_length(giga_barcode, i)
        if solution:
            print(f'solution for giga barcode: {solution}')
            print(len(solution))
            break
