from functools import wraps

from flask import request


DEMO_TOKEN = 'abcd12345'


def token_required(function):
    """Reject requests without the demo token before calling the resource method."""
    @wraps(function)
    def wrapper(*args, **kwargs):
        token = request.headers.get('Authorization')
        if token != DEMO_TOKEN:
            return {'message': 'Unauthorized invalid or missing token'}, 401
        return function(*args, **kwargs)

    return wrapper
