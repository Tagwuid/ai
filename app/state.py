from dataclasses import dataclass, field


@dataclass
class ServiceState:
    model_loaded: bool = False
    modules: dict[str, str] = field(
        default_factory=lambda: {"module1": "fake", "module2": "fake"}
    )
    real_mode: bool = False


state = ServiceState()
