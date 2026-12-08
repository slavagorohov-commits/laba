from sum_even import sum_even


def test_mixed_numbers():
    assert sum_even([1, 2, 3, 4, 5, 6]) == 12


def test_no_even_numbers():
    assert sum_even([1, 3, 5]) == 0


def test_empty_list():
    assert sum_even([]) == 0


def test_negative_numbers():
    assert sum_even([-4, -3, 10]) == 6


def test_zero():
    assert sum_even([0, 7]) == 0
