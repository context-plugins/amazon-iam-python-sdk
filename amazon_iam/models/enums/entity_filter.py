from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EntityFilter(str, Enum):
    """The entity type to use for filtering the results. For example, when EntityFilter is Role, only the roles that are
    attached to the specified policy are returned. This parameter is optional. If it is not included, all attached
    entities (users, groups, and roles) are returned. The argument for this parameter must be one of the valid values
    listed below."""

    USER = "User"
    ROLE = "Role"
    GROUP = "Group"
    LOCAL_MANAGED_POLICY = "LocalManagedPolicy"
    AWS_MANAGED_POLICY = "AWSManagedPolicy"

    __str__ = str.__str__


EntityFilterOrStr: TypeAlias = Annotated[EntityFilter | str, open_enum_validator(EntityFilter)]
