from flask import Flask, Request, request
from datetime import datetime

app = Flask(__name__)


@app.route("/transaction", methods=['POST'])
def transaction_endpoint() -> Request:
    transaction_data = filter_data(request.json)
    if not validate_data(transaction_data):
        return 'Invalid Data', 400

    return 202


def filter_data(data: dict) -> dict:
    return {
        'partner_id': data.get('partner_id'),
        'merchant_id': data.get('merchant_id'),
        'revenue_total': data.get('revenue_total'),
        'transaction_count': data.get('transaction_count'),
        'currency': data.get('currency'),
        'transaction_type': data.get('transaction_type'),
        'description': data.get('description'),
        'start_time': data.get('start_time'),
        'end_time': data.get('end_time')
    }


def validate_data(data: dict) -> bool:
    if not isinstance(data.get('partner_id'), int):
        return False
    if not isinstance(data.get('merchant_id'), int):
        return False
    if not isinstance(data.get('revenue_total'), float):
        return False
    if not isinstance(data.get('transaction_count'), int):
        return False
    if not isinstance(data.get('currency'), str):
        return False
    if not isinstance(data.get('transaction_type'), str):
        return False
    if not data.get('transaction_type').upper() not in {'SALE', 'RETURN'}:
        return False
    try:
        datetime.strptime(data.get('start_time'))
        datetime.strptime(data.get('end_time'))
    except TypeError:
        return False
    return True
