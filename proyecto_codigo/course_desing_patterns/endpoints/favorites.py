from flask_restful import Resource, reqparse
from utils.auth import token_required
from utils.repository_factory import RepositoryFactory
from services.favorite_service import FavoriteService


class FavoritesResource(Resource):
    def __init__(self):
        repository = RepositoryFactory().create_favorite_repository()
        self.service = FavoriteService(repository)

    @token_required
    def get(self):
        return self.service.get_all(), 200

    @token_required
    def post(self):
        parser = reqparse.RequestParser()
        parser.add_argument('user_id', type=int, required=True, help='User ID')
        parser.add_argument('product_id', type=int, required=True, help='Product ID')
        args = parser.parse_args()
        favorite = self.service.add(args['user_id'], args['product_id'])
        return {'message': 'Product added to favorites', 'favorite': favorite}, 201

    @token_required
    def delete(self):
        parser = reqparse.RequestParser()
        parser.add_argument('user_id', type=int, required=True, help='User ID')
        parser.add_argument('product_id', type=int, required=True, help='Product ID')

        args = parser.parse_args()
        self.service.remove(args['user_id'], args['product_id'])

        return {'message': 'Product removed from favorites'}, 200
