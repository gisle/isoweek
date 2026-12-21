from datetime import date

import numpy as np

from isoweek import Week


def test_numpy_integer_week_has_the_same_monday_as_a_python_integer():
    week = Week(2024, np.int64(2))
    try:
        monday = week.monday()
    except TypeError as error:
        raise AssertionError("A NumPy week number must work in date arithmetic") from error
    assert monday == date(2024, 1, 8)
