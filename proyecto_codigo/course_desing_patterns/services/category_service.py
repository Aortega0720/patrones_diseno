from utils.identifiers import next_id


class CategoryNameRequiredError(Exception):
    """Indica que se recibió un nombre de categoría vacío."""


class CategoryAlreadyExistsError(Exception):
    """Indica que ya existe una categoría con el mismo nombre."""


class CategoryNotFoundError(Exception):
    """Indica que no se encontró la categoría solicitada."""


class CategoryService:
    """Aplica las reglas de consulta, creación y eliminación de categorías."""

    def __init__(self, repository):
        self.repository = repository

    def get_all(self):
        return self.repository.get_all()

    def get_by_id(self, category_id):
        return next(
            (category for category in self.repository.get_all()
             if category['id'] == category_id),
            None,
        )

    def create(self, name):
        if not name:
            raise CategoryNameRequiredError

        categories = self.repository.get_all()
        if any(category['name'] == name for category in categories):
            raise CategoryAlreadyExistsError

        category = {'id': next_id(categories), 'name': name}
        self.repository.add(category)
        return category

    def delete(self, name):
        if not name:
            raise CategoryNameRequiredError

        categories = self.repository.get_all()
        if not any(category['name'] == name for category in categories):
            raise CategoryNotFoundError

        self.repository.remove_by_name(name)
