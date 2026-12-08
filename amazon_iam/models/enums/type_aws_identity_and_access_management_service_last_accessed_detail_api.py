from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsIdentityAndAccessManagementServiceLastAccessedDetailApi(str, Enum):
    """The type of entity (user or role)."""

    USER = "USER"
    ROLE = "ROLE"
    GROUP = "GROUP"

    __str__ = str.__str__


TypeAwsIdentityAndAccessManagementServiceLastAccessedDetailApiOrStr: TypeAlias = Annotated[
    TypeAwsIdentityAndAccessManagementServiceLastAccessedDetailApi | str,
    open_enum_validator(TypeAwsIdentityAndAccessManagementServiceLastAccessedDetailApi),
]
