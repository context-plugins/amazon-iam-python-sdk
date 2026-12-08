from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SortKey(str, Enum):
    """The key that is used to sort the results. If you choose the namespace key, the results are returned in
    alphabetical order. If you choose the time key, the results are sorted numerically by the date and time."""

    SERVICE_NAMESPACE_ASCENDING = "SERVICE_NAMESPACE_ASCENDING"
    SERVICE_NAMESPACE_DESCENDING = "SERVICE_NAMESPACE_DESCENDING"
    LAST_AUTHENTICATED_TIME_ASCENDING = "LAST_AUTHENTICATED_TIME_ASCENDING"
    LAST_AUTHENTICATED_TIME_DESCENDING = "LAST_AUTHENTICATED_TIME_DESCENDING"

    __str__ = str.__str__


SortKeyOrStr: TypeAlias = Annotated[SortKey | str, open_enum_validator(SortKey)]
