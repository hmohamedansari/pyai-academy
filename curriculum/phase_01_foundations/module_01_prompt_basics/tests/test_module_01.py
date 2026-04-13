from pathlib import Path
import importlib.util


def load_student_module():
    student_path = Path(__file__).resolve().parents[1] / "lab" / "student.py"
    spec = importlib.util.spec_from_file_location("student", student_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_format_prompt():
    student = load_student_module()
    assert student.format_prompt("Alice") == "Hello, Alice!"


def test_create_prompt():
    student = load_student_module()
    assert student.create_prompt("Bob", "AI") == "Tell me about AI, Bob!"
