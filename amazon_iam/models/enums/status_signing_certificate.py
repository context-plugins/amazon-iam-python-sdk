from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusSigningCertificate(str, Enum):
    """The status of the signing certificate. Active means that the key is valid for API calls, while Inactive means it
    is not."""

    ACTIVE = "Active"
    INACTIVE = "Inactive"
    EXPIRED = "Expired"

    __str__ = str.__str__


StatusSigningCertificateOrStr: TypeAlias = Annotated[
    StatusSigningCertificate | str, open_enum_validator(StatusSigningCertificate)
]
