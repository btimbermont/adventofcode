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


def get_step(offset_from_seed: int):
    step = (isqrt(8 * offset_from_seed + 1) - 1) // 2
    offset = offset_from_seed - step * (step + 1) // 2
    return step, offset


def get_character(seed, character_index):
    while character_index >= len(seed):
        print(f'char at {character_index} was copied from...')
        offset_from_seed = character_index - len(seed)
        step_number, pos_in_step = get_step(offset_from_seed)
        step_number = step_number
        character_index = step_number + (step_number - pos_in_step)
        print(f'...{character_index}!')
    return seed[character_index]


if __name__ == '__main__':
    # test input
    seed = 'abcde'
    pw_start = 60
    pw_length = 8
    # input
    seed = 'qkbfmvhp'
    pw_start = 1453
    pw_length = 16
    print('part 1')
    extended_seed = extend_seed(seed, pw_start + pw_length)
    password = extended_seed[pw_start - 1:pw_start - 1 + pw_length]
    print(f'password: {password}')

    print('part2')
    pw_start += 100000000000000
    pw = ''.join([get_character(seed, i) for i in range(pw_start-1, pw_start-1 + pw_length)])
    print(pw)
