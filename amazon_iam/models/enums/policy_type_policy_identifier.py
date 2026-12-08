from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PolicyTypePolicyIdentifier(str, Enum):
    """The policy type to identify. All policies of the specified type are matched."""

    INLINE = "inline"
    AWS_MANAGED = "aws-managed"
    USER_MANAGED = "user-managed"
    PERMISSION_BOUNDARY = "permission-boundary"
    SCP = "scp"
    RCP = "rcp"

    __str__ = str.__str__


PolicyTypePolicyIdentifierOrStr: TypeAlias = Annotated[
    PolicyTypePolicyIdentifier | str, open_enum_validator(PolicyTypePolicyIdentifier)
]
