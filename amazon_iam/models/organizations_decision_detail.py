from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OrganizationsDecisionDetail(SdkBaseModel):
    allowed_by_organizations: Optional[bool] = Field(default=UNSET, alias="AllowedByOrganizations")
    """Specifies whether the simulated operation is allowed by the Organizations service control policies that impact
    the simulated user's account."""


class OrganizationsDecisionDetailDict(TypedDict):
    allowed_by_organizations: NotRequired[bool]
