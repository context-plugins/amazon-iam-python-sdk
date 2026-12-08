from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReportFormat(str, Enum):
    """The format (MIME type) of the credential report."""

    TEXT_CSV = "text/csv"

    __str__ = str.__str__


ReportFormatOrStr: TypeAlias = Annotated[ReportFormat | str, open_enum_validator(ReportFormat)]
