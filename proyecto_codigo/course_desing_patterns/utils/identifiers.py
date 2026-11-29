def next_id(records):
    """Devuelve un ID mayor que todos los identificadores presentes en los registros."""
    return max((record.get('id', 0) for record in records), default=0) + 1
