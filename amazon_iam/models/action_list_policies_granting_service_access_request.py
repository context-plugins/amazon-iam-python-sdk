from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionListPoliciesGrantingServiceAccessRequest(SdkBaseModel):
    action: Literal["ListPoliciesGrantingServiceAccess"] = Field(
        default="ListPoliciesGrantingServiceAccess", alias="Action"
    )
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """Use this parameter only when paginating results and only after you receive a response indicating that the results
    are truncated. Set it to the value of the Marker element in the response that you received to indicate where the
    next call should start."""

    arn: str = Field(alias="Arn")
    """The ARN of the IAM identity (user, group, or role) whose policies you want to list."""

    service_namespaces: list[str] = Field(alias="ServiceNamespaces")
    """The service namespace for the Amazon Web Services services whose policies you want to list. To learn the service
    namespace for a service, see Actions, resources, and condition keys for Amazon Web Services services in the IAM User
    Guide. Choose the name of the service to view details for that service. In the first paragraph, find the service
    prefix. For example, (service prefix: a4b). For more information about service namespaces, see Amazon Web Services
    service namespaces in the Amazon Web Services General Reference."""


class ActionListPoliciesGrantingServiceAccessRequestDict(TypedDict):
    action: Literal["ListPoliciesGrantingServiceAccess"]
    version: Literal["2010-05-08"]
    marker: NotRequired[str]
    arn: str
    service_namespaces: list[str]
