from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GenerateServiceLastAccessedDetailsResponse(SdkBaseModel):
    job_id: Optional[str] = Field(default=UNSET, alias="JobId")
    """The JobId that you can use in the GetServiceLastAccessedDetails or GetServiceLastAccessedDetailsWithEntities
    operations. The JobId returned by GenerateServiceLastAccessedDetail must be used by the same role within a session,
    or by the same user when used to call GetServiceLastAccessedDetail."""


class GenerateServiceLastAccessedDetailsResponseDict(TypedDict):
    job_id: NotRequired[str]
