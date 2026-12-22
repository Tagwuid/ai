import os
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Literal

Mode = Literal["fake", "real"]


class ConfigurationError(ValueError):
    pass


@dataclass(frozen=True)
class Settings:
    mode: Mode
    hf_token: str | None


def load_settings(environment: Mapping[str, str] | None = None) -> Settings:
    source = os.environ if environment is None else environment
    mode = source.get("TAGWUID_AI_MODE", "fake").strip().lower()

    if mode == "fake":
        return Settings(mode="fake", hf_token=None)

    if mode == "real":
        hf_token = source.get("HF_TOKEN", "").strip()
        if not hf_token:
            raise ConfigurationError(
                "HF_TOKEN is required when TAGWUID_AI_MODE=real"
            )
        return Settings(mode="real", hf_token=hf_token)

    raise ConfigurationError(
        "TAGWUID_AI_MODE must be either 'fake' or 'real'"
    )
