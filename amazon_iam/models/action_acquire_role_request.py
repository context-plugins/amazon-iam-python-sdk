from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .replacement_value_entry import ReplacementValueEntry, ReplacementValueEntryDict


class ActionAcquireRoleRequest(SdkBaseModel):
    action: Literal["AcquireRole"] = Field(default="AcquireRole", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    template_arn: str = Field(alias="TemplateArn")
    """The Amazon Resource Name (ARN) of the role template to create the role from. For more information about ARNs, see
    Amazon Resource Names (ARNs) in the Amazon Web Services General Reference."""

    template_minor_version: Optional[int] = Field(default=UNSET, alias="TemplateMinorVersion")
    """The minor version of the role template to use. If you do not specify a minor version, the service uses the
    template's default minor version."""

    replacement_values: Optional[dict[str, ReplacementValueEntry]] = Field(default=UNSET, alias="ReplacementValues")
    """A map of values to substitute for the parameters that are defined in the role template version. Each key is a
    parameter name from the template, and each value is a structure that contains the replacement values for that
    parameter."""


class ActionAcquireRoleRequestDict(TypedDict):
    action: Literal["AcquireRole"]
    version: Literal["2010-05-08"]
    template_arn: str
    template_minor_version: NotRequired[int]
    replacement_values: NotRequired[dict[str, ReplacementValueEntryDict]]
