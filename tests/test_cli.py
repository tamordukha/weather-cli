import weather.cli as cli
import sys
import pytest

def test_parse_args():
    test_args = ["prog", "--city", "Baku", "--verbose"]
    sys.argv = test_args

    args = cli.parse_args()

    assert args.city == "Baku"
    assert args.verbose is True
