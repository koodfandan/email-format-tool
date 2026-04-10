import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from converter import parse_template, template_to_regex, convert_line, convert_batch


def test_parse_template():
    assert parse_template("{email}:{password}") == ["email", "password"]
    assert parse_template("{email}----{password}----{recovery}") == ["email", "password", "recovery"]
    assert parse_template("no fields") == []


def test_regex_simple():
    regex = template_to_regex("{email}:{password}")
    m = regex.match("test@gmail.com:abc123")
    assert m is not None
    assert m.group("email") == "test@gmail.com"
    assert m.group("password") == "abc123"


def test_regex_dashes():
    regex = template_to_regex("{email}----{password}")
    m = regex.match("hello@qq.com----xyz789")
    assert m is not None
    assert m.group("email") == "hello@qq.com"
    assert m.group("password") == "xyz789"


def test_regex_three_fields():
    regex = template_to_regex("{email}----{password}----{recovery}")
    m = regex.match("a@b.com----pass1----rec@b.com")
    assert m is not None
    assert m.group("email") == "a@b.com"
    assert m.group("password") == "pass1"
    assert m.group("recovery") == "rec@b.com"


def test_convert_line():
    regex = template_to_regex("{email}----{password}")
    result = convert_line("test@gmail.com----abc123", regex, "{email}:{password}")
    assert result == "test@gmail.com:abc123"


def test_convert_line_three_to_two():
    regex = template_to_regex("{email}----{password}----{recovery}")
    result = convert_line("a@b.com----pass----rec@c.com", regex, "{email}|{password}")
    assert result == "a@b.com|pass"


def test_convert_line_no_match():
    regex = template_to_regex("{email}:{password}")
    result = convert_line("no-separator-here", regex, "{email}|{password}")
    assert result is None


def test_convert_batch():
    data = """test@gmail.com----abc123
hello@qq.com----xyz789
bad line
foo@bar.com----pass1"""

    result, success, failed = convert_batch(data, "{email}----{password}", "{email}:{password}")
    assert success == 3
    assert failed == 1
    lines = result.split("\n")
    assert lines[0] == "test@gmail.com:abc123"
    assert lines[1] == "hello@qq.com:xyz789"
    assert lines[2] == "foo@bar.com:pass1"


def test_convert_batch_deduplicate():
    data = """a@b.com:pass1
a@b.com:pass1
c@d.com:pass2"""

    result, success, failed = convert_batch(data, "{email}:{password}", "{email}:{password}",
                                             remove_duplicates=True)
    assert success == 2
    lines = result.split("\n")
    assert len(lines) == 2


def test_convert_batch_remove_empty():
    data = """a@b.com:pass1

c@d.com:pass2
"""
    result, success, failed = convert_batch(data, "{email}:{password}", "{email}|{password}",
                                             remove_empty=True)
    assert success == 2
    assert "a@b.com|pass1" in result


def test_special_chars_in_separator():
    regex = template_to_regex("{email}|{password}")
    m = regex.match("test@gmail.com|abc123")
    assert m is not None
    assert m.group("email") == "test@gmail.com"
    assert m.group("password") == "abc123"


def test_space_separator():
    regex = template_to_regex("{email} {password}")
    m = regex.match("test@gmail.com abc123")
    assert m is not None
    assert m.group("email") == "test@gmail.com"
    assert m.group("password") == "abc123"


if __name__ == "__main__":
    import pytest
    pytest.main([__file__, "-v"])
