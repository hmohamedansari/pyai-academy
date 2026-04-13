from pathlib import Path
import importlib.util
import sys


def load_student_module():
    student_path = Path(__file__).with_name("student.py")
    if "student" in sys.modules:
        del sys.modules["student"]

    spec = importlib.util.spec_from_file_location("student", student_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run_test(func_name, args, expected):
    student = load_student_module()
    try:
        func = getattr(student, func_name)
        result = func(*args)
    except Exception as exc:
        print(f"ERROR {func_name}{args}: {exc}")
        return False

    if result == expected:
        print(f"PASS  {func_name}{args} -> {result}")
        return True

    print(f"FAIL  {func_name}{args}: expected '{expected}', got '{result}'")
    return False


def main():
    tests = [
        ("format_prompt", ("Alice",), "Hello, Alice!"),
        ("create_prompt", ("Bob", "AI"), "Tell me about AI, Bob!"),
    ]

    print("--- Running Module 01 Lab Checks ---")
    passed = 0
    for func_name, args, expected in tests:
        if run_test(func_name, args, expected):
            passed += 1

    print(f"\nPassed {passed}/{len(tests)} checks.")
    if passed == len(tests):
        print("Module 01 complete.")
    else:
        print("Update lab/student.py and run again.")


if __name__ == "__main__":
    main()
