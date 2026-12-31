"""menu.py: the menu, reading what the user types, and showing the results.

Done for you: show_menu() prints the menu from the CONVERSIONS table.
Yours: TODO 3 to TODO 6. Run "python check.py" after each one.

run() does not call input() and print() by name: it gets them as ask and say. The real program passes
input and print; check.py passes stand-ins that type answers and collect the lines, which is how a program
that talks to a person can still be tested automatically.
"""
from __future__ import annotations

import math

from conversions import CONVERSIONS

QUIT_WORDS = {'0', 'q', 'quit', 'exit'}
PROMPT = 'Choose a conversion (0 to quit): '


def show_menu(say=print):
    """Print the menu: one column for each group (Length, Weight, Temperature). Done for you."""
    groups: dict[str, list[str]] = {}
    for number, (group, unit_from, unit_to, _) in enumerate(CONVERSIONS, 1):
        groups.setdefault(group, []).append(f'{number:>3}  {unit_from} to {unit_to}')
    width = max(len(line) for lines in groups.values() for line in lines) + 3
    columns = list(groups.items())
    say('Unit converter: choose a number, then type the amount.')
    say(''.join(f'  {group:<{width - 2}}' for group, _ in columns).rstrip())
    for row in range(max(len(lines) for _, lines in columns)):
        cells = [lines[row] if row < len(lines) else '' for _, lines in columns]
        say(''.join(f'{cell:<{width}}' for cell in cells).rstrip())
    say('  0  quit')


# ------------------------------------------------------------------------------ TODO 3: the menu choice
def read_choice(text: str) -> int | None:
    """What the user typed at the menu -> the number of a conversion, from 1 to len(CONVERSIONS).
    0, q, quit and exit (in any case, with spaces around) mean quit: return None.
    Anything else raises ValueError with a message that says what to type instead."""
    text = text.strip().lower()

    if text in QUIT_WORDS:
        return None

    if text.isdigit():
        choice = int(text)

        if 1 <= choice <= len(CONVERSIONS):
            return choice

    raise ValueError(
        f"Enter a number from 1 to {len(CONVERSIONS)}, or 0 to quit."
    )
# ------------------------------------------------------------------------------ TODO 4: the amount
def read_number(text: str) -> float:
    text = text.strip().replace(",", "")

    try:
        number = float(text)

        if not math.isfinite(number):
            raise ValueError("Enter a finite number.")

        return number

    except ValueError:
        raise ValueError("Enter a valid number.")
    """What the user typed as the amount -> a float.
    Allowed: spaces around it, a minus sign, a decimal point, and commas between digits, which are
    removed (1,500 and 1,00,000 both work). Empty input, words, nan and infinity raise ValueError."""
    raise NotImplementedError('TODO 4: read the amount')


# ------------------------------------------------------------------------------ TODO 5: the result line
def format_result(amount: float, unit_from: str, result: float, unit_to: str) -> str:
    if round(amount, 2) == 0:
        amount = 0.0

    if round(result, 2) == 0:
        result = 0.0

    return f"{amount:.2f} {unit_from} = {result:.2f} {unit_to}"
    """10, 'km', 6.2137119, 'miles' -> '10.00 km = 6.21 miles': both numbers to two decimal places.
    A result that rounds to zero is shown as 0.00, never -0.00."""
    raise NotImplementedError('TODO 5: the result line')


# ------------------------------------------------------------------------------ TODO 6: the menu loop
def run(ask, say) -> int:
    count = 0

    show_menu(say)

    try:
        while True:
            try:
                choice = read_choice(ask(PROMPT))

                if choice is None:
                    break

                amount = read_number(ask("Enter amount: "))

                group, unit_from, unit_to, convert = CONVERSIONS[choice - 1]

                result = convert(amount)

                say(format_result(amount, unit_from, result, unit_to))

                count += 1

            except ValueError as error:
                say(str(error))

    except (EOFError, KeyboardInterrupt):
        pass

    return count
    """The whole program: show the menu once, then ask for a choice and an amount, again and again.
    ask(prompt) returns what the user typed; say(text) shows one line. Wrong input shows a message
    and asks again, so nothing the user types can crash the program. It stops on a quit choice, or
    when ask() raises EOFError (input ended) or KeyboardInterrupt (Ctrl + C).
    Returns how many conversions were done."""
    raise NotImplementedError('TODO 6: the menu loop')
