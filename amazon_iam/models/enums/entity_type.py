from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EntityType(str, Enum):
    """The type of entity (user or role) that used the policy to access the service to which the inline policy is
    attached. This field is null for managed policies. For more information about these policy types, see Managed
    policies and inline policies in the IAM User Guide."""

    USER = "USER"
    ROLE = "ROLE"
    GROUP = "GROUP"

    __str__ = str.__str__


EntityTypeOrStr: TypeAlias = Annotated[EntityType | str, open_enum_validator(EntityType)]
