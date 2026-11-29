from flask_restful import Resource, reqparse
from utils.auth import token_required
from utils.identifiers import next_id
from utils.repository_factory import RepositoryFactory

class CategoriesResource(Resource):
    def __init__(self):

        self.repository = RepositoryFactory().create_category_repository()
        self.categories_data = self.repository.get_all()
        self.parser = reqparse.RequestParser()

    @token_required
    def get(self, category_id=None):
        if category_id is not None:
            category = next((p for p in self.categories_data if p['id'] == category_id), None)
            if category is not None:
                return category
            else:
                return {'message': 'Category not found'}, 404
         
        return self.categories_data 

    @token_required
    def post(self):
        self.parser.add_argument('name', type=str, required=True, help='Name of the category')
 
        args = self.parser.parse_args()
        print("*****",args)
        new_category_name = args['name']
        if not new_category_name:
            return {'message': 'Category name is required'}, 400

        categories = self.categories_data
        if any(category['name'] == new_category_name for category in categories):
            return {'message': 'Category already exists'}, 400

        new_category = {
                'id': next_id(self.categories_data),
                'name': new_category_name
        }

        categories.append(new_category)
        self.categories_data = categories
        
        self.repository.add(new_category)

        return {'message': 'Category added successfully'}, 201

    @token_required
    def delete(self):
        self.parser.add_argument('name', type=str, required=True, help='Name of the category')
        args = self.parser.parse_args()
        category_name = args['name']
 
        if not category_name:
            return {'message': 'Category name is required'}, 400

        category_to_remove = next((cat for cat in self.categories_data if cat["name"] == category_name), None)

        if category_to_remove is None:
            return {'message': 'Category not found'}, 404
        else:
            categories = [cat for cat in self.categories_data if cat["name"] != category_name]
            self.categories_data = categories
            self.repository.remove_by_name(category_name)

            return {'message': 'Category removed successfully'}, 200

