from decorators import to_string


@to_string
def add(a, b):
    return a + b


@to_string
def square(x):
    return x ** 2


@to_string
def average(*numbers):
    return sum(numbers) / len(numbers)


def show(name, value):
    print(name, "->", value, type(value))


def main():
    show("add(5, 7)", add(5, 7))
    show("square(4)", square(4))
    show("average(10, 20, 30)", average(10, 20, 30))


if __name__ == "__main__":
    main()
