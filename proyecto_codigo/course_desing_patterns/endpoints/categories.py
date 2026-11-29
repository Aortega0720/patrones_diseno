from flask_restful import Resource, reqparse
from utils.auth import token_required
from utils.repository_factory import RepositoryFactory
from services.category_service import (
    CategoryAlreadyExistsError,
    CategoryNameRequiredError,
    CategoryNotFoundError,
    CategoryService,
)

class CategoriesResource(Resource):
    def __init__(self):

        repository = RepositoryFactory().create_category_repository()
        self.service = CategoryService(repository)
        self.parser = reqparse.RequestParser()

    @token_required
    def get(self, category_id=None):
        if category_id is not None:
            category = self.service.get_by_id(category_id)
            if category is not None:
                return category
            else:
                return {'message': 'Category not found'}, 404
         
        return self.service.get_all()

    @token_required
    def post(self):
        self.parser.add_argument('name', type=str, required=True, help='Name of the category')
 
        args = self.parser.parse_args()
        category_name = args['name']
        try:
            self.service.create(category_name)
        except CategoryNameRequiredError:
            return {'message': 'Category name is required'}, 400
        except CategoryAlreadyExistsError:
            return {'message': 'Category already exists'}, 400

        return {'message': 'Category added successfully'}, 201

    @token_required
    def delete(self):
        self.parser.add_argument('name', type=str, required=True, help='Name of the category')
        args = self.parser.parse_args()
        category_name = args['name']
        try:
            self.service.delete(category_name)
        except CategoryNameRequiredError:
            return {'message': 'Category name is required'}, 400
        except CategoryNotFoundError:
            return {'message': 'Category not found'}, 404

        return {'message': 'Category removed successfully'}, 200

