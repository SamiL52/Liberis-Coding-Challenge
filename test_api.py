from api import filter_data, validate_data
import pytest


@pytest.fixture
def dummy_data() -> dict:
    return {
        'partner_id': 1234,
        'merchant_id': 5678,
        'revenue_total': 327.54,
        'transaction_count': 22,
        'currency': 'USD',
        'transaction_type': 'SALE',
        'description': None,
        'start_time': '10:18 12/03/2025',
        'end_time': '10:18 13/03/2025',
        'extra_field': 'hello'
    }


@pytest.fixture
def filtered_dummy_data() -> dict:
    return {
        'partner_id': 1234,
        'merchant_id': 5678,
        'revenue_total': 327.54,
        'transaction_count': 22,
        'currency': 'USD',
        'transaction_type': 'SALE',
        'description': None,
        'start_time': '10:18 12/03/2025',
        'end_time': '10:18 13/03/2025'
    }


def test_filter_data_valid_length(dummy_data) -> None:
    assert len(filter_data(dummy_data)) == 9


def test_validate_data_valid(filtered_dummy_data) -> None:
    assert validate_data(filtered_dummy_data) == True


# TODO: test for correct error being raised
def test_validate_data_invalid(filtered_dummy_data) -> None:
    filtered_dummy_data['partner_id'] = 'abc'
    assert validate_data(filtered_dummy_data) == False
