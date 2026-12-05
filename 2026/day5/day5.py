import re
from dataclasses import dataclass
from typing import Callable

APPEND_BUTTON = re.compile(r'\[(\d+)]')
MULTIPLY_BUTTON = re.compile(r'\[\*(\d+)]')
DIVIDE_BUTTON = re.compile(r'\[/(\d+)]')
REPLACE_BUTTON = re.compile(r'\[(\d+)->(\d+)]')
OCT_BUTTON = '[oct]'
BKSP_BUTTON = '[bksp]'


@dataclass
class Button:
    name: str
    method: Callable[[str], str]

    def apply(self, value: str) -> str:
        return self.method(value)


def parse_button(input: str) -> Button:
    input = input.strip()
    # append
    match = APPEND_BUTTON.match(input)
    if match:
        return Button(input, lambda v: v + match.group(1))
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


if __name__ == '__main__':
    b = parse_button('[oct]')
    print(b.apply('123'))
    print(b.apply('1'))
    print(b.apply('0'))
