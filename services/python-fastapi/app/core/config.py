"""Define la configuración base del servicio."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    """Representa la configuración mínima del servicio."""

    environment: str = "development"
