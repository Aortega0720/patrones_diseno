from utils.identifiers import next_id


class ProductService:
    """Aplica las reglas de consulta y creación de productos."""

    def __init__(self, repository):
        self.repository = repository

    def get_all(self, category=None):
        products = self.repository.get_all()
        if category:
            category_name = category.lower()
            return [
                product for product in products
                if product['category'].lower() == category_name
            ]
        return products

    def get_by_id(self, product_id):
        return next(
            (product for product in self.repository.get_all()
             if product['id'] == product_id),
            None,
        )

    def create(self, name, category, price):
        products = self.repository.get_all()
        product = {
            'id': next_id(products),
            'name': name,
            'category': category,
            'price': price,
        }
        self.repository.add(product)
        return product
