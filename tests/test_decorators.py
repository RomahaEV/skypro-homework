import pytest
from src.decorators import log


# ---------------------------
# Тест успешного выполнения
# ---------------------------

def test_log_success_console(capsys):
    @log()
    def add(a, b):
        return a + b

    result = add(2, 3)

    captured = capsys.readouterr()

    assert result == 5
    assert "START: add" in captured.out
    assert "SUCCESS: add" in captured.out
    assert "result=5" in captured.out


# ---------------------------
# Тест обработки исключения
# ---------------------------

def test_log_exception_console(capsys):
    @log()
    def divide(a, b):
        return a / b

    with pytest.raises(ZeroDivisionError):
        divide(10, 0)

    captured = capsys.readouterr()

    assert "START: divide" in captured.out
    assert "ERROR: divide" in captured.out
    assert "ZeroDivisionError" in captured.out
    assert "args=(10, 0)" in captured.out


# ---------------------------
# Тест логирования в файл
# ---------------------------

def test_log_to_file(tmp_path):
    log_file = tmp_path / "test.log"

    @log(filename=str(log_file))
    def multiply(a, b):
        return a * b

    result = multiply(4, 5)

    assert result == 20
    assert log_file.exists()

    content = log_file.read_text(encoding="utf-8")

    assert "START: multiply" in content
    assert "SUCCESS: multiply" in content
    assert "result=20" in content


# ---------------------------
# Тест логирования ошибки в файл
# ---------------------------

def test_log_exception_to_file(tmp_path):
    log_file = tmp_path / "error.log"

    @log(filename=str(log_file))
    def divide(a, b):
        return a / b

    with pytest.raises(ZeroDivisionError):
        divide(1, 0)

    content = log_file.read_text(encoding="utf-8")

    assert "ERROR: divide" in content
    assert "ZeroDivisionError" in content
    assert "args=(1, 0)" in content