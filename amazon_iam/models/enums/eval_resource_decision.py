from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EvalResourceDecision(str, Enum):
    """The result of the simulation of the simulated API operation on the resource specified in EvalResourceName."""

    ALLOWED = "allowed"
    EXPLICIT_DENY = "explicitDeny"
    IMPLICIT_DENY = "implicitDeny"

    __str__ = str.__str__


EvalResourceDecisionOrStr: TypeAlias = Annotated[EvalResourceDecision | str, open_enum_validator(EvalResourceDecision)]
