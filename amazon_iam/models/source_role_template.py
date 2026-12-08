from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SourceRoleTemplate(SdkBaseModel):
    template_arn: str = Field(alias="TemplateArn")
    """The Amazon Resource Name (ARN) of the role template that the role was created from."""

    template_minor_version: int = Field(alias="TemplateMinorVersion")
    """The minor version of the role template that was used to create the role."""


class SourceRoleTemplateDict(TypedDict):
    template_arn: str
    template_minor_version: int
