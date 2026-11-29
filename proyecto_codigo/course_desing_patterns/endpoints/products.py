from flask_restful import Resource, reqparse
from flask import request
from utils.auth import token_required
from utils.repository_factory import RepositoryFactory
from services.product_service import ProductService

class ProductsResource(Resource):
    def __init__(self):
       
        repository = RepositoryFactory().create_product_repository()
        self.service = ProductService(repository)
        
    @token_required
    def get(self, product_id=None):
        category_filter = request.args.get('category')

        if category_filter:
            return self.service.get_all(category_filter)
        
        if product_id is not None:
            product = self.service.get_by_id(product_id)
            if product is not None:
                return product
            else:
                return {'message': 'Product not found'}, 404
              
        return self.service.get_all()

    @token_required
    def post(self):
        parser = reqparse.RequestParser()
        parser.add_argument('name', type=str, required=True, help='Name of the product')
        parser.add_argument('category', type=str, required=True, help='Category of the product')
        parser.add_argument('price', type=float, required=True, help='Price of the product')

        args = parser.parse_args()
        product = self.service.create(args['name'], args['category'], args['price'])
        return {'mensaje': 'Product added', 'product': product}, 201


