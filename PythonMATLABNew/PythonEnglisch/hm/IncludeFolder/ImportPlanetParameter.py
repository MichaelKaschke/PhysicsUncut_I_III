"""Read the planet table from Fingerübungen der Physik (Kaschke & Cartarius)."""

import numpy as np
import pandas as pd


def import_planet_parameter(filename, data_lines=None):
    """Read the first five columns, retaining the original names and missing values.

    File lines start at 1. By default skip the header. A scalar gives the
    first line, and pairs give inclusive intervals with np.inf for the end.
    The four numeric columns give mass (kg), orbital scale (m), density
    (kg/m³) and radius (m). The last rows include nonplanetary references.
    """
    if data_lines is None:
        data_lines = 2
    if np.isscalar(data_lines):
        data_lines = [[data_lines, np.inf]]
    intervals = np.atleast_2d(data_lines)

    return pd.read_csv(
        filename,
        sep=";",
        header=None,
        names=["Name", "Masse", "aP", "rhoP", "RP"],
        usecols=range(5),
        dtype={
            "Name": "string",
            "Masse": float,
            "aP": float,
            "rhoP": float,
            "RP": float,
        },
        skiprows=lambda i: not any(lo <= i + 1 <= hi for lo, hi in intervals),
        skip_blank_lines=False,
        index_col=False,
    )
