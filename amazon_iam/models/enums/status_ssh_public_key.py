from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusSshPublicKey(str, Enum):
    """The status of the SSH public key. Active means that the key can be used for authentication with an CodeCommit
    repository. Inactive means that the key cannot be used."""

    ACTIVE = "Active"
    INACTIVE = "Inactive"
    EXPIRED = "Expired"

    __str__ = str.__str__


StatusSshPublicKeyOrStr: TypeAlias = Annotated[StatusSshPublicKey | str, open_enum_validator(StatusSshPublicKey)]
