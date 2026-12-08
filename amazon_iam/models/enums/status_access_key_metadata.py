from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAccessKeyMetadata(str, Enum):
    """The status of the access key. Active means that the key is valid for API calls; Inactive means it is not."""

    ACTIVE = "Active"
    INACTIVE = "Inactive"
    EXPIRED = "Expired"

    __str__ = str.__str__


StatusAccessKeyMetadataOrStr: TypeAlias = Annotated[
    StatusAccessKeyMetadata | str, open_enum_validator(StatusAccessKeyMetadata)
]
