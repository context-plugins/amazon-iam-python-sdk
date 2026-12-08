from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy_granting_service_access import PolicyGrantingServiceAccess, PolicyGrantingServiceAccessDict


class ListPoliciesGrantingServiceAccessEntry(SdkBaseModel):
    service_namespace: Optional[str] = Field(default=UNSET, alias="ServiceNamespace")
    """The namespace of the service that was accessed. To learn the service namespace of a service, see Actions,
    resources, and condition keys for Amazon Web Services services in the Service Authorization Reference. Choose the
    name of the service to view details for that service. In the first paragraph, find the service prefix. For example,
    (service prefix: a4b). For more information about service namespaces, see Amazon Web Services service namespaces in
    the Amazon Web Services General Reference."""

    policies: Optional[list[PolicyGrantingServiceAccess]] = Field(default=UNSET, alias="Policies")
    """The PoliciesGrantingServiceAccess object that contains details about the policy."""


class ListPoliciesGrantingServiceAccessEntryDict(TypedDict):
    service_namespace: NotRequired[str]
    policies: NotRequired[list[PolicyGrantingServiceAccessDict]]
