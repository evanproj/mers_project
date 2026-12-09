class TeacherDatabaseRouter:
    """Keep teacher records in the shared PostgreSQL database."""

    teacher_app = 'teachers'
    database = 'default'

    def db_for_read(self, model, **hints):
        if model._meta.app_label == self.teacher_app:
            return self.database
        return None

    def db_for_write(self, model, **hints):
        if model._meta.app_label == self.teacher_app:
            return self.database
        return None

    def allow_relation(self, obj1, obj2, **hints):
        if self.teacher_app in {obj1._meta.app_label, obj2._meta.app_label}:
            return obj1._state.db == obj2._state.db
        return None

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        return None
