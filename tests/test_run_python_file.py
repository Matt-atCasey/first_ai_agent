from functions.run_python_file import run_python_file


def test():
    result = run_python_file("calculator", "main.py")
    print("Result for test calculator in main.py:")
    print(result)
    print("")

    result = run_python_file("calculator", "main.py", ["3 + 5"])
    print("Result for test 2:")
    print(result)

    result = run_python_file("calculator", "tests.py")
    print("Result for test 3:")
    print(result)

    result = run_python_file("calculator", "../main.py")
    print("Result for test 4:")
    print(result)

    result = run_python_file("calculator", "nonexistent.py")
    print("Result for test 5:")
    print(result)

    result = run_python_file("calculator", "lorem.txt")
    print("Result for test 6:")
    print(result)


if __name__ == "__main__":
    test()
