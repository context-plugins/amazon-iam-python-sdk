from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .role_template_version import RoleTemplateVersion, RoleTemplateVersionDict


class GetRoleTemplateVersionResponse(SdkBaseModel):
    role_template_version: RoleTemplateVersion = Field(alias="RoleTemplateVersion")


class GetRoleTemplateVersionResponseDict(TypedDict):
    role_template_version: RoleTemplateVersionDict
