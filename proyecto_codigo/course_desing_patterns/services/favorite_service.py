class FavoriteService:
    """Aplica las operaciones de consulta y edición de favoritos."""

    def __init__(self, repository):
        self.repository = repository

    def get_all(self):
        return self.repository.get_all()

    def add(self, user_id, product_id):
        favorite = {'user_id': user_id, 'product_id': product_id}
        self.repository.add(favorite)
        return favorite

    def remove(self, user_id, product_id):
        favorites = self.repository.get_all()
        remaining_favorites = [
            favorite for favorite in favorites
            if not (
                favorite['user_id'] == user_id
                and favorite['product_id'] == product_id
            )
        ]
        self.repository.save_all(remaining_favorites)
