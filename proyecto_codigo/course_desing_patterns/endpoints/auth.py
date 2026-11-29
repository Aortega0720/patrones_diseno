from flask import request
from flask_restful import Resource

from utils.auth import DEMO_TOKEN

class AuthenticationResource(Resource):
    def post(self):
        username = request.json.get('username')
        password = request.json.get('password')

        if username == 'student' and password == 'desingp':
            return {'token': DEMO_TOKEN}, 200
        else:
            return {'message': 'unauthorized'}, 401



