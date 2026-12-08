from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVariantAkjshq(str, Enum):
    """The status you want to assign to the secret access key. Active means that the key can be used for programmatic
    calls to Amazon Web Services, while Inactive means that the key cannot be used."""

    ACTIVE = "Active"
    INACTIVE = "Inactive"
    EXPIRED = "Expired"

    __str__ = str.__str__


StatusVariantAkjshqOrStr: TypeAlias = Annotated[StatusVariantAkjshq | str, open_enum_validator(StatusVariantAkjshq)]
