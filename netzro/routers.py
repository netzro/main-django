# routers.py
class DatabaseRouter:
    """
    A router to control all database operations on models for different databases.
    'default' contains all Django system models + any other apps not specified.
    """
    
    app_db_mapping = {
        'sales': 'sales',
        'weather_app': 'weather_db', 
        'news_app': 'news_db',
        'gifted': 'gifted_db',
        'accounts': 'accounts_db',  # Accounts app gets its own database
        # All Django system apps (auth, contenttypes, admin, sessions) stay in default
    }

    def db_for_read(self, model, **hints):
        """Suggest the database that should be used for reads."""
        return self.app_db_mapping.get(model._meta.app_label, 'default')

    def db_for_write(self, model, **hints):
        """Suggest the database that should be used for writes."""
        return self.app_db_mapping.get(model._meta.app_label, 'default')

    def allow_relation(self, obj1, obj2, **hints):
        """Allow relations if models are in the same database OR between accounts and default."""
        db1 = self.app_db_mapping.get(obj1._meta.app_label, 'default')
        db2 = self.app_db_mapping.get(obj2._meta.app_label, 'default')
        
        # Allow relations within the same database
        if db1 == db2:
            return True
            
        # Allow relations between accounts_db and default (for auth integration)
        if {db1, db2} == {'accounts_db', 'default'}:
            return True
            
        return False

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        """Ensure that apps get created on the right database."""
        target_db = self.app_db_mapping.get(app_label, 'default')
        return db == target_db