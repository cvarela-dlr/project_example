import pytest
import math

from fieldcheck import ndvi_value


def test_check_bands_values():
    assert ndvi_value(0.2, 0.6, 0) == pytest.approx(1.0)
    assert math.isnan(ndvi_value(0, 0, 0))
    assert math.isnan(ndvi_value(math.nan, 0.4, 0))
    assert math.isnan(ndvi_value(0.2, 0.8, 1))
    assert math.isnan(ndvi_value(1.2, 0.4, 0))

