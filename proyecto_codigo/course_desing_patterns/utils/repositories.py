from utils.json_store import JsonStore


class JsonCollectionRepository:
    """Provee operaciones comunes para una colección guardada en JSON."""

    def __init__(self, file_path, collection_name, store=None):
        self.store = store or JsonStore(file_path)
        self.collection_name = collection_name

    def get_all(self):
        data = self.store.load()
        return data.get(self.collection_name, [])

    def save_all(self, records):
        data = self.store.load()
        data[self.collection_name] = records
        self.store.save(data)

    def add(self, record):
        records = self.get_all()
        records.append(record)
        self.save_all(records)


class ProductRepository(JsonCollectionRepository):
    """Accede a la colección de productos."""

    def __init__(self, file_path='db.json'):
        super().__init__(file_path, 'products')


class CategoryRepository(JsonCollectionRepository):
    """Accede a la colección de categorías."""

    def __init__(self, file_path='db.json'):
        super().__init__(file_path, 'categories')

    def remove_by_name(self, category_name):
        categories = self.get_all()
        remaining_categories = [
            category for category in categories
            if category.get('name') != category_name
        ]
        self.save_all(remaining_categories)
        return len(remaining_categories) != len(categories)


class FavoriteRepository(JsonCollectionRepository):
    """Accede a la colección de favoritos."""

    def __init__(self, file_path='db.json'):
        super().__init__(file_path, 'favorites')
