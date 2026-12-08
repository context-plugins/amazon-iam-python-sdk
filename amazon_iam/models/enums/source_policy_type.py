from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourcePolicyType(str, Enum):
    """The type of the policy."""

    USER = "user"
    GROUP = "group"
    ROLE = "role"
    AWS_MANAGED = "aws-managed"
    USER_MANAGED = "user-managed"
    RESOURCE = "resource"
    NONE = "none"

    __str__ = str.__str__


SourcePolicyTypeOrStr: TypeAlias = Annotated[SourcePolicyType | str, open_enum_validator(SourcePolicyType)]
