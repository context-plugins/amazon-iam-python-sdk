from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVariantJnmtou(str, Enum):
    """The status to assign to the SSH public key. Active means that the key can be used for authentication with an
    CodeCommit repository. Inactive means that the key cannot be used."""

    ACTIVE = "Active"
    INACTIVE = "Inactive"
    EXPIRED = "Expired"

    __str__ = str.__str__


StatusVariantJnmtouOrStr: TypeAlias = Annotated[StatusVariantJnmtou | str, open_enum_validator(StatusVariantJnmtou)]
