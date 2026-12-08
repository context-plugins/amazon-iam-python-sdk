from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.enabled_feature import EnabledFeatureOrStr


class DisableOrganizationsRootCredentialsManagementResponse(SdkBaseModel):
    organization_id: Optional[str] = Field(default=UNSET, alias="OrganizationId")
    """The unique identifier (ID) of an organization."""

    enabled_features: Optional[list[EnabledFeatureOrStr]] = Field(default=UNSET, alias="EnabledFeatures")
    """The features enabled for centralized root access for member accounts in your organization."""


class DisableOrganizationsRootCredentialsManagementResponseDict(TypedDict):
    organization_id: NotRequired[str]
    enabled_features: NotRequired[list[EnabledFeatureOrStr]]
