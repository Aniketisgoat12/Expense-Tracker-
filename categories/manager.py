from database.db import get_categories, add_category

def fetch_all_categories():
    """Returns a list of all category names."""
    return get_categories()

def create_new_category(name):
    """Adds a new category. Returns True if successful, False if it already exists."""
    if not name or name.strip() == "":
        return False
    return add_category(name.strip())
