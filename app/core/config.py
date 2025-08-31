from decouple import config

class Settings:
    DATABASE_URL: str = config("DATABASE_URL", default="postgresql://user:password@localhost/workout_db")
    SECRET_KEY: str = config("SECRET_KEY", default="your-secret-key-here")
    DEBUG: bool = config("DEBUG", default=True, cast=bool)

settings = Settings()

