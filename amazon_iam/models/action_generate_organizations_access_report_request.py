from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionGenerateOrganizationsAccessReportRequest(SdkBaseModel):
    action: Literal["GenerateOrganizationsAccessReport"] = Field(
        default="GenerateOrganizationsAccessReport", alias="Action"
    )
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    entity_path: str = Field(alias="EntityPath")
    """The path of the Organizations entity (root, OU, or account). You can build an entity path using the known
    structure of your organization. For example, assume that your account ID is 123456789012 and its parent OU ID is
    ou-rge0-awsabcde. The organization root ID is r-f6g7h8i9j0example and your organization ID is o-a1b2c3d4e5. Your
    entity path is o-a1b2c3d4e5/r-f6g7h8i9j0example/ou-rge0-awsabcde/123456789012."""

    organizations_policy_id: Optional[str] = Field(default=UNSET, alias="OrganizationsPolicyId")
    """The identifier of the Organizations service control policy (SCP). This parameter is optional. This ID is used to
    generate information about when an account principal that is limited by the SCP attempted to access an Amazon Web
    Services service."""


class ActionGenerateOrganizationsAccessReportRequestDict(TypedDict):
    action: Literal["GenerateOrganizationsAccessReport"]
    version: Literal["2010-05-08"]
    entity_path: str
    organizations_policy_id: NotRequired[str]
