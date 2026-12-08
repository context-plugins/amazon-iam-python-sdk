from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .role import Role, RoleDict


class GetRoleResponse(SdkBaseModel):
    role: Role = Field(alias="Role")


class GetRoleResponseDict(TypedDict):
    role: RoleDict
