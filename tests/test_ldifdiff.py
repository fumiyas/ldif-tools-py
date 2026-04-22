import itertools
import pathlib

import pytest

from ldifdiff import main

DATA_DIR = pathlib.Path(__file__).parent / "data" / "diff"

TEST_DIFF_CASES = sorted(
    {p.stem.rsplit(".", 1)[0] for p in DATA_DIR.glob("*.a.ldif")}
)

TEST_PARSE_CASES = sorted(
    {p.stem.rsplit(".", 1)[0] for p in DATA_DIR.glob("*.0.ldif")}
)


@pytest.mark.parametrize("case", TEST_DIFF_CASES)
def test_ldifdiff_diff(case, capsys):
    file_a = DATA_DIR / f"{case}.a.ldif"  # old
    file_b = DATA_DIR / f"{case}.b.ldif"  # new
    file_c = DATA_DIR / f"{case}.c.ldif"  # diff

    main([str(file_a), str(file_b)])

    captured = capsys.readouterr()
    expected = file_c.read_text()
    assert captured.out == expected


@pytest.mark.parametrize("case", TEST_PARSE_CASES)
def test_ldifdiff_parse(case, capsys):
    files = sorted(DATA_DIR.glob(f"{case}.*.ldif"))
    assert len(files) >= 2, f"Need at least 2 files for case {case!r}"

    for file_a, file_b in itertools.permutations(files, 2):
        main([str(file_a), str(file_b)])
        captured = capsys.readouterr()
        assert captured.out == "", (
            f"Expected no diff between {file_a.name} and {file_b.name},"
            f" got:\n{captured.out}"
        )
