from math import isqrt


def extend_seed(seed, required_length):
    step = 0
    while (len(seed) < required_length):
        print(f'Step {step + 1}:\n{seed}')
        extension = seed[step:step + step + 1]
        extension = extension[::-1]
        seed = seed + extension
        print(seed)
        step += 1
    return seed

def get_step(offset_from_seed):
    m = (isqrt(8 * offset_from_seed + 1) - 1) // 2
    step = m + 1
    offset = offset_from_seed - m * (m + 1) // 2
    return step, offset

def get_characters(seed, character_index):
    character_index -= len(seed)
    while character_index >= 0:
        step_number, pos_in_step = get_step(character_index)
        character_index = step_number + (step_number - pos_in_step) - len(seed)
        print(f'char {character_index} is from {step_number} offset {pos_in_step}')
    return seed[character_index+len(seed)]


if __name__ == '__main__':
    # test input
    seed = 'abcde'
    pw_start = 60
    pw_length = 8
    # input
    # seed = 'qkbfmvhp'
    # pw_start = 1453
    # pw_length = 16
    print('part 1')
    extended_seed = extend_seed(seed, pw_start + pw_length)
    password = extended_seed[pw_start - 1:pw_start - 1 + pw_length]
    print(f'pwssword: {password}')

    print('part2')
    for i in range(100):
        print(f'{i}: {get_characters(seed, i)}')
