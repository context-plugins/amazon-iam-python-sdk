from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionGetRoleTemplateVersionRequest(SdkBaseModel):
    action: Literal["GetRoleTemplateVersion"] = Field(default="GetRoleTemplateVersion", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    template_arn: str = Field(alias="TemplateArn")
    """The Amazon Resource Name (ARN) of the role template whose version you want to retrieve. For more information
    about ARNs, see Amazon Resource Names (ARNs) in the Amazon Web Services General Reference."""

    minor_version: Optional[int] = Field(default=UNSET, alias="MinorVersion")
    """The minor version of the role template to retrieve. If you do not specify a minor version, the service returns
    the template's default minor version."""


class ActionGetRoleTemplateVersionRequestDict(TypedDict):
    action: Literal["GetRoleTemplateVersion"]
    version: Literal["2010-05-08"]
    template_arn: str
    minor_version: NotRequired[int]
