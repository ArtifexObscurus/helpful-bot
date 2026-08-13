def id_generator(start_id: int = 0):
    """Generate a unique identifier."""
    id = start_id
    def generate_next_id():
        nonlocal id
        id += 1
        return id
    return generate_next_id