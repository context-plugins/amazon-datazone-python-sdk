from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Orchestrator(str, Enum):
    """The orchestrator of the hyper pod properties."""

    EKS = "EKS"
    SLURM = "SLURM"

    __str__ = str.__str__


OrchestratorOrStr: TypeAlias = Annotated[Orchestrator | str, open_enum_validator(Orchestrator)]
