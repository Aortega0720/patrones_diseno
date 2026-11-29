import json


class JsonStore:
    """Lee y escribe los datos completos de un archivo JSON."""

    def __init__(self, file_path):
        self.file_path = file_path

    def load(self):
        try:
            with open(self.file_path, 'r') as json_file:
                return json.load(json_file)
        except FileNotFoundError:
            return {}

    def save(self, data):
        with open(self.file_path, 'w') as json_file:
            json.dump(data, json_file, indent=4)
