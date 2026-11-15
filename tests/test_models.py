

def test_z_suffix_parses_on_every_supported_python():
    """`Z` is what the API returns by default; 3.9 and 3.10 reject it natively."""
    import datetime as dt

    from thirdtrail.models import _dt

    got = _dt("2026-12-21T08:38:11Z")
    assert got == dt.datetime(2026, 12, 21, 8, 38, 11, tzinfo=dt.timezone.utc)
    assert _dt("2026-06-21T04:56:40+01:00").utcoffset() == dt.timedelta(hours=1)
