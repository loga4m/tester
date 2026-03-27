from tester import Tester

if __name__ == "__main__":
    tester = Tester("Example Unit Test")
    tester.assertEqual(1, 2)
    tester.assertEqual(7, 7)
    tester.run_tests()

