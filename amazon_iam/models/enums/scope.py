from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Scope(str, Enum):
    """The scope to use for filtering the results. To list only Amazon Web Services managed policies, set Scope to AWS.
    To list only the customer managed policies in your Amazon Web Services account, set Scope to Local. This parameter
    is optional. If it is not included, or if it is set to All, all policies are returned."""

    ALL = "All"
    AWS = "AWS"
    LOCAL = "Local"

    __str__ = str.__str__


ScopeOrStr: TypeAlias = Annotated[Scope | str, open_enum_validator(Scope)]
