from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EvalDecision(str, Enum):
    """The result of the simulation."""

    ALLOWED = "allowed"
    EXPLICIT_DENY = "explicitDeny"
    IMPLICIT_DENY = "implicitDeny"

    __str__ = str.__str__


EvalDecisionOrStr: TypeAlias = Annotated[EvalDecision | str, open_enum_validator(EvalDecision)]
