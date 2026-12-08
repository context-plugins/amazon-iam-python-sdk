from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionListOpenIdConnectProviderTagsRequest(SdkBaseModel):
    action: Literal["ListOpenIDConnectProviderTags"] = Field(default="ListOpenIDConnectProviderTags", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    open_id_connect_provider_arn: str = Field(alias="OpenIDConnectProviderArn")
    """The ARN of the OpenID Connect (OIDC) identity provider whose tags you want to see. This parameter allows (through
    its regex pattern) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces.
    You can also include any of the following characters: _+=,.@-"""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """Use this parameter only when paginating results and only after you receive a response indicating that the results
    are truncated. Set it to the value of the Marker element in the response that you received to indicate where the
    next call should start."""

    max_items: Optional[int] = Field(default=UNSET, alias="MaxItems")
    """Use this only when paginating results to indicate the maximum number of items you want in the response. If
    additional items exist beyond the maximum you specify, the IsTruncated response element is true. If you do not
    include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when
    there are more results available. In that case, the IsTruncated response element returns true, and Marker contains a
    value to include in the subsequent call that tells the service where to continue from."""


class ActionListOpenIdConnectProviderTagsRequestDict(TypedDict):
    action: Literal["ListOpenIDConnectProviderTags"]
    version: Literal["2010-05-08"]
    open_id_connect_provider_arn: str
    marker: NotRequired[str]
    max_items: NotRequired[int]
