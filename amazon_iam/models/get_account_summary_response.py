from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetAccountSummaryResponse(SdkBaseModel):
    summary_map: Optional[dict[str, int]] = Field(default=UNSET, alias="SummaryMap")
    """A set of key–value pairs containing information about IAM entity usage and IAM quotas."""


class GetAccountSummaryResponseDict(TypedDict):
    summary_map: NotRequired[dict[str, int]]
