from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PolicyRole(SdkBaseModel):
    role_name: Optional[str] = Field(default=UNSET, alias="RoleName")
    """The name (friendly name, not ARN) identifying the role."""

    role_id: Optional[str] = Field(default=UNSET, alias="RoleId")
    """The stable and unique string identifying the role. For more information about IDs, see IAM identifiers in the IAM
    User Guide."""


class PolicyRoleDict(TypedDict):
    role_name: NotRequired[str]
    role_id: NotRequired[str]
