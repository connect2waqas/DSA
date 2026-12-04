if __package__:
    from .patterns import pattern_7
else:
    from patterns import pattern_7


def _read_integer(prompt: str, minimum: int):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Please enter a valid integer.")
            continue
        except EOFError:
            return None

        if value < minimum:
            print("Please enter a value of at least {}.".format(minimum))
            continue
        return value

def main() -> None:
    number = _read_integer("Enter a number: ", 0)
    if number is None:
        return

    for _ in range(number):
        size = _read_integer("Enter pattern size: ", 1)
        if size is None:
            return
        pattern_7(size)

if __name__ == "__main__":
    main()