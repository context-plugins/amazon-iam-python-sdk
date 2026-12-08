from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AssignmentStatus(str, Enum):
    """The status (Unassigned or Assigned) of the devices to list. If you do not specify an AssignmentStatus, the
    operation defaults to Any, which lists both assigned and unassigned virtual MFA devices.,"""

    ASSIGNED = "Assigned"
    UNASSIGNED = "Unassigned"
    ANY = "Any"

    __str__ = str.__str__


AssignmentStatusOrStr: TypeAlias = Annotated[AssignmentStatus | str, open_enum_validator(AssignmentStatus)]
