from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status(str, Enum):
    """The status of the access key. Active means that the key is valid for API calls, while Inactive means it is
    not."""

    ACTIVE = "Active"
    INACTIVE = "Inactive"
    EXPIRED = "Expired"

    __str__ = str.__str__


StatusOrStr: TypeAlias = Annotated[Status | str, open_enum_validator(Status)]
