from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EvalDecisionDetails(str, Enum):
    ALLOWED = "allowed"
    EXPLICIT_DENY = "explicitDeny"
    IMPLICIT_DENY = "implicitDeny"

    __str__ = str.__str__


EvalDecisionDetailsOrStr: TypeAlias = Annotated[EvalDecisionDetails | str, open_enum_validator(EvalDecisionDetails)]
