from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .role import Role, RoleDict


class UpdateRoleDescriptionResponse(SdkBaseModel):
    role: Optional[Role] = Field(default=UNSET, alias="Role")


class UpdateRoleDescriptionResponseDict(TypedDict):
    role: NotRequired[RoleDict]
