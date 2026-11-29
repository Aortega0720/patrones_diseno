from flask_restful import Resource, reqparse
from utils.auth import token_required
from utils.repository_factory import RepositoryFactory


class FavoritesResource(Resource):
    def __init__(self):
        self.repository = RepositoryFactory().create_favorite_repository()
        self.favorites = self.repository.get_all()

    @token_required
    def get(self):
        return self.repository.get_all(), 200

    @token_required
    def post(self):
        parser = reqparse.RequestParser()
        parser.add_argument('user_id', type=int, required=True, help='User ID')
        parser.add_argument('product_id', type=int, required=True, help='Product ID')
        args = parser.parse_args()
        new_favorite = {
            'user_id': args['user_id'],
            'product_id': args['product_id']
        }

        self.favorites.append(new_favorite)
        self.repository.add(new_favorite)
        return {'message': 'Product added to favorites', 'favorite': new_favorite}, 201

    @token_required
    def delete(self):
        parser = reqparse.RequestParser()
        parser.add_argument('user_id', type=int, required=True, help='User ID')
        parser.add_argument('product_id', type=int, required=True, help='Product ID')

        args = parser.parse_args()
        user_id = args['user_id']
        product_id = args['product_id']

        # Encuentra y elimina el producto de favoritos
        self.favorites = [favorite for favorite in self.favorites
                          if not (favorite['user_id'] == user_id and favorite['product_id'] == product_id)]
        self.repository.save_all(self.favorites)

        return {'message': 'Product removed from favorites'}, 200
