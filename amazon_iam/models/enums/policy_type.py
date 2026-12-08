from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PolicyType(str, Enum):
    """The policy type. For more information about these policy types, see Managed policies and inline policies in the
    IAM User Guide."""

    INLINE = "INLINE"
    MANAGED = "MANAGED"

    __str__ = str.__str__


PolicyTypeOrStr: TypeAlias = Annotated[PolicyType | str, open_enum_validator(PolicyType)]
