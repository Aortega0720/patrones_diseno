from pathlib import Path

from utils.repositories import (
    CategoryRepository,
    FavoriteRepository,
    ProductRepository,
)


class RepositoryFactory:
    """Construye repositorios configurados para usar el archivo de datos."""

    def __init__(self, data_file_path=None):
        if data_file_path is None:
            data_file_path = Path(__file__).resolve().parent.parent / 'db.json'
        self.data_file_path = Path(data_file_path).resolve()

    def create_product_repository(self):
        return ProductRepository(self.data_file_path)

    def create_category_repository(self):
        return CategoryRepository(self.data_file_path)

    def create_favorite_repository(self):
        return FavoriteRepository(self.data_file_path)
