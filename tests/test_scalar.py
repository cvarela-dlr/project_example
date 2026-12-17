import pytest
import math

from fieldcheck import ndvi_value


def check_bands_values():
    assert math.isnan(ndvi_value(0, 0, 0))
    assert math.isnan(ndvi_value(math.nan, 0.4, 0))
    assert math.isnan(ndvi_value(0.2, 0.8, 1))
    assert math.isnan(ndvi_value(1.2, 0.4, 0))

