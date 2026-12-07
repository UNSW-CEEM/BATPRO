"""Checks that the batpro package is installed and can be imported."""


def test_package_imports():
    # The import sits inside the test so that a failure shows up as a failed
    # test with a clear message, not as an error while pytest collects tests.
    import batpro

    assert batpro.__name__ == "batpro"
