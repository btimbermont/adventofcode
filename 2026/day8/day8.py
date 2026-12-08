def extend_seed(seed, required_length):
    step = 0
    while (len(seed) < required_length):
        print(f'Step {step+1}:\n{seed}')
        extension = seed[step:step + step + 1]
        extension = extension[::-1]
        seed = seed + extension
        print(seed)
        step += 1
    return seed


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
    password = extended_seed[pw_start-1:pw_start-1 + pw_length]
    print(f'pwssword: {password}')
