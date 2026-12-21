from dataclasses import dataclass, field


@dataclass(frozen=True)
class Settings:
    DATABASE_URL: str
    cors_allowed_origin: list[str] = field(default_factory=lambda: ["http://localhost:3000"])


def get_settings() -> Settings:
    return Settings(
        DATABASE_URL="postgresql+psycopg://postgres:admin@localhost:15432/postgres",
    )


settings = get_settings()