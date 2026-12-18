"""Small, readable research-calculation example for the workshop."""

import logging
import math

import numpy as np

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s",
)
logger = logging.getLogger(__name__)


def ndvi_value(red, nir, quality):
    """Lab 2: extract the script's calculation for one observation.
    
    Parameters
    ----------
    red : float
        Red reflectance value, expected in [0, 1].
    nir : float
        Near-infrared reflectance value, expected in [0, 1].
    quality : int
        Quality flag, expected to be 0 (good) or 1 (bad).

    Examples
    --------
    >>> ndvi_value(0.2, 0.6, 0)
    0.5
    >>> ndvi_value(0.2, 0.8, 1)
    nan
    """
    # Move the calculation from archive/analysis.py here; return its value.
    # Preserve its existing numerical behavior for now, including its defects.
    # raise NotImplementedError("Extract the per-row calculation from analysis.py")
    red = float(red)
    nir = float(nir)
    quality = int(quality)

    if red + nir <= 1e-3:
        value = float("nan")
        logger.info(f"Excluded because red + nir = 0, with red: {red} and nir: {nir}")
    elif red > 1:
        value = float("nan")
        logger.info(f"Excluded because red = {red} > 1")
    elif nir > 1:
        value = float("nan")
        logger.info(f"Excluded because nir = {nir} > 1")
    elif math.isnan(red):
        value = float("nan")
        logger.info(f"Excluded because red is {red}")
    elif math.isnan(nir):
        value = float("nan")
        logger.info(f"Excluded because nir is {nir}")
    elif quality == 1:
        value = float("nan")
        logger.info(f"Excluded because quality = {quality}")
    else:
        value = (nir - red) / (nir + red)

    return value


def ndvi(red, nir, quality):
    """Supplied wrapper: apply the scalar function to equally shaped 1-D inputs."""
    red = np.asarray(red, dtype=float)
    nir = np.asarray(nir, dtype=float)
    quality = np.asarray(quality)
    if red.ndim != 1 or nir.shape != red.shape or quality.shape != red.shape:
        raise ValueError("red, nir, and quality must be equally shaped 1-D arrays")
    result = []
    for index in range(len(red)):
        result.append(ndvi_value(red[index], nir[index], quality[index]))
    return np.array(result, dtype=float)


def summarize(values):
    """Lab 2: extract the script's filtering, counting, and mean calculation."""
    values = np.asarray(values, dtype=float)
    if values.ndim != 1:
        raise ValueError("values must be 1-D")
    # Supplied boundary: the extracted loop works with ordinary Python numbers.
    values = values.tolist()
    # Move the finite-value loop and summary calculations here.
    # Return n_total, n_valid, and mean_ndvi in a dictionary.
    # Use None for an empty mean so the supplied CLI can reject that analysis.
    # raise NotImplementedError("Extract the summary from analysis.py")

    valid_values = []
    for value in values:
        if math.isfinite(value) and not math.isnan(value):
            valid_values.append(value)

    n = len(valid_values)

    if valid_values:
        mean = sum(valid_values) / len(valid_values)
    else:
        mean = None

    print("total:", len(values), "valid:", n, "mean:", mean)
    return {
        "n_total": len(values),
        "n_valid": n,
        "mean_ndvi": sum(valid_values) / len(valid_values),
    }
