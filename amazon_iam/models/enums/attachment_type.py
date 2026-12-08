from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttachmentType(str, Enum):
    """The type of IAM entity that the inline policy is attached to."""

    USER = "user"
    GROUP = "group"
    ROLE = "role"

    __str__ = str.__str__


AttachmentTypeOrStr: TypeAlias = Annotated[AttachmentType | str, open_enum_validator(AttachmentType)]
