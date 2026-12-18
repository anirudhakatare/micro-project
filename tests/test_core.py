import string

import pytest

from passgen.core import AMBIGUOUS, MAX_LENGTH, MIN_LENGTH, SYMBOLS, Options, generate, strength_label
from passgen.cli import main as cli_main


def test_length_is_respected():
    for n in (MIN_LENGTH, 16, MAX_LENGTH):
        assert len(generate(Options(length=n)).password) == n


def test_each_selected_type_present():
    for _ in range(200):
        pw = generate(Options(length=MIN_LENGTH)).password
        assert any(c in string.ascii_uppercase for c in pw)
        assert any(c in string.ascii_lowercase for c in pw)
        assert any(c in string.digits for c in pw)
        assert any(c in SYMBOLS for c in pw)


def test_only_selected_types_used():
    pw = generate(Options(length=64, upper=False, lower=False, symbols=False)).password
    assert pw.isdigit()


def test_ambiguous_excluded():
    for _ in range(100):
        pw = generate(Options(length=64, exclude_ambiguous=True)).password
        assert not set(pw) & set(AMBIGUOUS)


def test_no_types_selected_raises():
    with pytest.raises(ValueError):
        generate(Options(upper=False, lower=False, digits=False, symbols=False))


@pytest.mark.parametrize("bad", [0, MIN_LENGTH - 1, MAX_LENGTH + 1])
def test_bad_length_raises(bad):
    with pytest.raises(ValueError):
        generate(Options(length=bad))


def test_passwords_differ():
    assert len({generate().password for _ in range(50)}) == 50


def test_strength_labels():
    assert strength_label(10)[0] == "Weak"
    assert strength_label(50)[0] == "Fair"
    assert strength_label(70)[0] == "Good"
    assert strength_label(100)[0] == "Strong"


def test_cli_ok(capsys):
    assert cli_main(["-l", "20", "-n", "3"]) == 0
    assert len(capsys.readouterr().out.strip().splitlines()) == 3


def test_cli_error(capsys):
    assert cli_main(["-l", "2"]) == 2
