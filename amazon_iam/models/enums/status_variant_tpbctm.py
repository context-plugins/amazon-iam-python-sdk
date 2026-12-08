from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVariantTpbctm(str, Enum):
    """The status you want to assign to the certificate. Active means that the certificate can be used for programmatic
    calls to Amazon Web Services Inactive means that the certificate cannot be used."""

    ACTIVE = "Active"
    INACTIVE = "Inactive"
    EXPIRED = "Expired"

    __str__ = str.__str__


StatusVariantTpbctmOrStr: TypeAlias = Annotated[StatusVariantTpbctm | str, open_enum_validator(StatusVariantTpbctm)]
