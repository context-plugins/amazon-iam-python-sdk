from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SummaryState(str, Enum):
    """State of summary generation. This generation process is asynchronous and this attribute indicates the state of
    the generation process."""

    AVAILABLE = "AVAILABLE"
    NOT_AVAILABLE = "NOT_AVAILABLE"
    NOT_SUPPORTED = "NOT_SUPPORTED"
    FAILED = "FAILED"

    __str__ = str.__str__


SummaryStateOrStr: TypeAlias = Annotated[SummaryState | str, open_enum_validator(SummaryState)]
