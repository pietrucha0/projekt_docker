class Config:
    SQLALCHEMY_DATABASE_URI = 'postgresql+psycopg2://tasks_user:tasks_pass@localhost:5432/tasks_db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = 'replace-me-with-a-secret'
