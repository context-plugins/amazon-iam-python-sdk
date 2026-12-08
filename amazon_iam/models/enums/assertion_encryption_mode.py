from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AssertionEncryptionMode(str, Enum):
    """Specifies the encryption setting for the SAML provider."""

    REQUIRED = "Required"
    ALLOWED = "Allowed"

    __str__ = str.__str__


AssertionEncryptionModeOrStr: TypeAlias = Annotated[
    AssertionEncryptionMode | str, open_enum_validator(AssertionEncryptionMode)
]
