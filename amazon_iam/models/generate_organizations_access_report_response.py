from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GenerateOrganizationsAccessReportResponse(SdkBaseModel):
    job_id: Optional[str] = Field(default=UNSET, alias="JobId")
    """The job identifier that you can use in the GetOrganizationsAccessReport operation."""


class GenerateOrganizationsAccessReportResponseDict(TypedDict):
    job_id: NotRequired[str]
