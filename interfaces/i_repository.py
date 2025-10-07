class IRepository:
    def save(self, entity): pass
    def get_by_id(self, entity_id): pass
    def update_status(self, entity_id, status): pass
    def list_all(self): pass
    def list_customers(self): pass
