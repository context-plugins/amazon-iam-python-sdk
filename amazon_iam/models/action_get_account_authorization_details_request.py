from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.filter import FilterOrStr


class ActionGetAccountAuthorizationDetailsRequest(SdkBaseModel):
    action: Literal["GetAccountAuthorizationDetails"] = Field(default="GetAccountAuthorizationDetails", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    filter: Optional[list[FilterOrStr]] = Field(default=UNSET, alias="Filter")
    """A list of entity types used to filter the results. Only the entities that match the types you specify are
    included in the output. Use the value LocalManagedPolicy to include customer managed policies. The format for this
    parameter is a comma-separated (if more than one) list of strings. Each string value in the list must be one of the
    valid values listed below."""

    max_items: Optional[int] = Field(default=UNSET, alias="MaxItems")
    """Use this only when paginating results to indicate the maximum number of items you want in the response. If
    additional items exist beyond the maximum you specify, the IsTruncated response element is true. If you do not
    include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when
    there are more results available. In that case, the IsTruncated response element returns true, and Marker contains a
    value to include in the subsequent call that tells the service where to continue from."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """Use this parameter only when paginating results and only after you receive a response indicating that the results
    are truncated. Set it to the value of the Marker element in the response that you received to indicate where the
    next call should start."""


class ActionGetAccountAuthorizationDetailsRequestDict(TypedDict):
    action: Literal["GetAccountAuthorizationDetails"]
    version: Literal["2010-05-08"]
    filter: NotRequired[list[FilterOrStr]]
    max_items: NotRequired[int]
    marker: NotRequired[str]
