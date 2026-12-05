import re
from dataclasses import dataclass, field
from typing import Callable, List

APPEND_BUTTON = re.compile(r'\[(\d+)]')
MULTIPLY_BUTTON = re.compile(r'\[\*(\d+)]')
DIVIDE_BUTTON = re.compile(r'\[/(\d+)]')
REPLACE_BUTTON = re.compile(r'\[(\d+)->(\d+)]')
OCT_BUTTON = '[oct]'
BKSP_BUTTON = '[bksp]'


@dataclass
class Button:
    name: str
    method: Callable[[str], str] = field(repr=False)

    def apply(self, value: str) -> str:
        return self.method(value)


def parse_button(input: str) -> Button:
    input = input.strip()
    # append
    match = APPEND_BUTTON.match(input)
    if match:
        return Button(input, lambda v: str(int(v + match.group(1))))
    # multiply
    match = MULTIPLY_BUTTON.match(input)
    if match:
        return Button(input, lambda v: str(int(v) * int(match.group(1))))
    # divide
    match = DIVIDE_BUTTON.match(input)
    if match:
        return Button(input, lambda v: str(int(v) // int(match.group(1))))
    # replace
    match = REPLACE_BUTTON.match(input)
    if match:
        return Button(input, lambda v: v.replace(match.group(1), match.group(2)))
    # oct
    if OCT_BUTTON == input:
        return Button(input, lambda v: oct(int(v))[2:])
    # bksp
    if BKSP_BUTTON == input:
        return Button(input, lambda v: v[:-1] if len(v) > 1 else '0')
    raise ValueError(f"Can't parse button {input}")


def possible_values(buttons: List[Button], max_presses: int) -> List[str]:
    possible_values = []
    values_to_explore = ['0']
    for current_pressed in range(max_presses):
        next_values_to_explore = []
        for value in values_to_explore:
            for button in buttons:
                next_value = button.apply(value)
                if next_value not in possible_values:
                    possible_values.append(next_value)
                    next_values_to_explore.append(next_value)
        values_to_explore = next_values_to_explore
    possible_values.sort(key=int)
    return possible_values


def all_possible_values(buttons: List[Button]) -> List[str]:
    possible_values = []
    values_to_explore = ['0']
    while len(values_to_explore) > 0:
        next_values_to_explore = []
        for value in values_to_explore:
            for button in buttons:
                next_value = button.apply(value)
                if len(next_value) <=4:
                    if next_value not in possible_values:
                        possible_values.append(next_value)
                        next_values_to_explore.append(next_value)
        values_to_explore = next_values_to_explore
    possible_values.sort(key=int)
    return possible_values


if __name__ == '__main__':
    with open('input.txt', 'r') as f:
        input = f.read()
    buttons = [parse_button(s) for s in input.split()]
    print(buttons)
    print('part 1')
    possible_values = possible_values(buttons, 3)
    vals = [int(v) for v in possible_values]
    print(sum(vals))
    print('part 2')
    possible_values = all_possible_values(buttons)
    vals = [int(v) for v in possible_values]
    print(sum(vals))
