from isoweek import Week


def test_max_year_stops_after_week_52():
    weeks = Week.weeks_of_year(9999)
    for number in range(1, 53):
        assert next(weeks, None) == Week(9999, number)
    try:
        after_last = next(weeks, None)
    except ValueError as error:
        after_last = error
    assert after_last is None, "iteration must stop normally before year 10000"
