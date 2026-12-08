from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Encoding(str, Enum):
    """Specifies the public key encoding format to use in the response. To retrieve the public key in ssh-rsa format,
    use SSH. To retrieve the public key in PEM format, use PEM."""

    SSH = "SSH"
    PEM = "PEM"

    __str__ = str.__str__


EncodingOrStr: TypeAlias = Annotated[Encoding | str, open_enum_validator(Encoding)]
