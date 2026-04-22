import pathlib

import pytest

from ldifdiff import main

DATA_DIR = pathlib.Path(__file__).parent / "data" / "diff"

TEST_CASES = sorted(
    {p.stem.rsplit(".", 1)[0] for p in DATA_DIR.glob("*.a.ldif")}
)


@pytest.mark.parametrize("case", TEST_CASES)
def test_ldifdiff(case, capsys):
    a_file = DATA_DIR / f"{case}.a.ldif"
    b_file = DATA_DIR / f"{case}.b.ldif"
    c_file = DATA_DIR / f"{case}.c.ldif"

    main([str(a_file), str(b_file)])

    captured = capsys.readouterr()
    expected = c_file.read_text()
    assert captured.out == expected
