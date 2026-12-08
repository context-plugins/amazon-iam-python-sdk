from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .role import Role, RoleDict


class CreateServiceLinkedRoleResponse(SdkBaseModel):
    role: Optional[Role] = Field(default=UNSET, alias="Role")


class CreateServiceLinkedRoleResponseDict(TypedDict):
    role: NotRequired[RoleDict]
