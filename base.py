from dataclasses import dataclass, field
from tester.core import Test, NumberedTest


@dataclass
class TesterBase:
    unit_test_name: str
    tests: list[Test] = field(default_factory=list)
    failed_tests: list[NumberedTest] = field(default_factory=list)
