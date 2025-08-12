# routers.py
class DatabaseRouter:
    # Easy to add new apps and their databases
    app_db_mapping = {
        'sales': 'sales',
        'gifted': 'gifted_db',
        'weather_app': 'weather_db',
        # Add new apps here as you scale:
        # 'inventory': 'inventory_db',
        # 'users': 'users_db',
        # 'analytics': 'analytics_db',
    }

    def db_for_read(self, model, **hints):
        return self.app_db_mapping.get(model._meta.app_label, 'default')

    def db_for_write(self, model, **hints):
        return self.app_db_mapping.get(model._meta.app_label, 'default')

    def allow_relation(self, obj1, obj2, **hints):
        """Allow relations if models are in the same database"""
        db1 = self.app_db_mapping.get(obj1._meta.app_label, 'default')
        db2 = self.app_db_mapping.get(obj2._meta.app_label, 'default')
        return db1 == db2

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        target_db = self.app_db_mapping.get(app_label, 'default')
        return db == target_db