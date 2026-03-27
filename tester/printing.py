from typing import Any
from tester.enums import IndicatorChars, Status
from tester.core import NumberedTest


def print_intro(unit_test_name: str) -> None:
    print_header(unit_test_name)


def print_failed_tests(failed_tests: list[NumberedTest]) -> None:
    print_header("Failed tests")

    if len(failed_tests) == 0:
        print("<None>")
        return

    for i, numbered_test in enumerate(failed_tests):
        if i != 0:
            print_div()
        print_label_value(
            f"#{numbered_test.test_number}",
            numbered_test.test.result.str_expression
        )
        print_tabbed_message(numbered_test.test.result.message)


def print_tabbed_message(message: str) -> None:
    print("Message:")
    message_lines: list[str] = message.split("\n")
    print("\n".join(["\t" + line for line in message_lines]))


def print_summary(total_tests: int, failed_tests: int) -> None:
    if total_tests < failed_tests or total_tests <= 0 or failed_tests < 0:
        return

    print_header("Summary")
    print_label_value("Total tests", total_tests)
    print_label_value("Passed", total_tests - failed_tests)
    print_label_value("Failed", failed_tests)

def print_label_value(label: str, value: Any) -> None:
    print(f"{label}: {value}")


def print_header(
    header: str,
    *,
    fill_char: str = "-",
    size: int = 50
) -> None:
    print()
    print(header.upper().center(size, fill_char))
    print()


def print_indicator(test_status: Status):
    if test_status == Status.SUCCESS:
        print(IndicatorChars.PASS, end="")
    elif test_status == Status.FAIL:
        print(IndicatorChars.FAIL, end="")


def print_div(char: str = "*", n: int = 50) -> None:
    print(char * n)
