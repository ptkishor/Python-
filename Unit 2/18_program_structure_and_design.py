"""Topic 36: Organize a program with constants, functions, and main()."""

PASS_MARK = 40


def result_for(mark):
    """Return a short result label for one mark."""
    if mark >= PASS_MARK:
        return "Pass"
    return "Try again"


def display_result(name, mark):
    """Display one student's result by using the helper function."""
    print(name + ":", mark, "-", result_for(mark))


def main():
    """Keep the program's main actions together."""
    display_result("Asha", 82)
    display_result("Ben", 35)


if __name__ == "__main__":
    main()
