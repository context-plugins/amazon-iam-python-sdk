from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionListServiceSpecificCredentialsRequest(SdkBaseModel):
    action: Literal["ListServiceSpecificCredentials"] = Field(default="ListServiceSpecificCredentials", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    user_name: Optional[str] = Field(default=UNSET, alias="UserName")
    """The name of the user whose service-specific credentials you want information about. If this value is not
    specified, then the operation assumes the user whose credentials are used to call the operation. This parameter
    allows (through its regex pattern) a string of characters consisting of upper and lowercase alphanumeric characters
    with no spaces. You can also include any of the following characters: _+=,.@-"""

    service_name: Optional[str] = Field(default=UNSET, alias="ServiceName")
    """Filters the returned results to only those for the specified Amazon Web Services service. If not specified, then
    Amazon Web Services returns service-specific credentials for all services."""

    all_users: Optional[bool] = Field(default=UNSET, alias="AllUsers")
    """A flag indicating whether to list service specific credentials for all users. This parameter cannot be specified
    together with UserName. When true, returns all credentials associated with the specified service."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """Use this parameter only when paginating results and only after you receive a response indicating that the results
    are truncated. Set it to the value of the Marker from the response that you received to indicate where the next call
    should start."""

    max_items: Optional[int] = Field(default=UNSET, alias="MaxItems")
    """Use this only when paginating results to indicate the maximum number of items you want in the response. If
    additional items exist beyond the maximum you specify, the IsTruncated response element is true."""


class ActionListServiceSpecificCredentialsRequestDict(TypedDict):
    action: Literal["ListServiceSpecificCredentials"]
    version: Literal["2010-05-08"]
    user_name: NotRequired[str]
    service_name: NotRequired[str]
    all_users: NotRequired[bool]
    marker: NotRequired[str]
    max_items: NotRequired[int]
