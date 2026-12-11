class Accumulator:
    def __init__(self, value: int):
        self.value = value

    def execute(self, line: str):
        if not line.startswith('acc = '):
            raise ValueError('fInvalid line: {line}')
        action = line.split('= ')[1]
        if 'if' in action:
            action, condition = action.split('if')
            condition = condition.replace('acc', str(self.value))
            skip = not(eval(condition))
            if skip:
                print(f'Skipping line {line} because value of acc is {self.value}')
                return
        action = action.strip()
        action = action.replace('acc', str(self.value))
        self.value = eval(action)
        print(f'result of {line}: {self.value}')

if __name__ == '__main__':
    with open('test_input.txt') as f:
        lines = [l.strip() for l in f.readlines()]
    print('part 1')
    accumulator = Accumulator(2026)
    for line in lines:
        accumulator.execute(line)
    print(accumulator.value)
