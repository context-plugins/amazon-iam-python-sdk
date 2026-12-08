from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .role import Role, RoleDict


class CreateRoleResponse(SdkBaseModel):
    role: Role = Field(alias="Role")


class CreateRoleResponseDict(TypedDict):
    role: RoleDict
