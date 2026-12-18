import json

import pytest

from fieldcheck.cli import main


def test_json_report(tmp_path):
    input = "data/tiny.csv"
    output = tmp_path / "report.json"
    main([input, "--output", str(output)])
    text = output.read_text()
    result = json.loads(text)
    assert result["n_total"] == pytest.approx(8)
    assert result["n_valid"] == pytest.approx(4)
    assert result["mean_ndvi"] == pytest.approx(0.25)
    assert output.exists()
