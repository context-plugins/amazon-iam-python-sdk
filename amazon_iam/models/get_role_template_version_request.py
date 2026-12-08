from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetRoleTemplateVersionRequest(SdkBaseModel):
    template_arn: str = Field(alias="TemplateArn")
    """The Amazon Resource Name (ARN) of the role template whose version you want to retrieve. For more information
    about ARNs, see Amazon Resource Names (ARNs) in the Amazon Web Services General Reference."""

    minor_version: Optional[int] = Field(default=UNSET, alias="MinorVersion")
    """The minor version of the role template to retrieve. If you do not specify a minor version, the service returns
    the template's default minor version."""


class GetRoleTemplateVersionRequestDict(TypedDict):
    template_arn: str
    minor_version: NotRequired[int]
