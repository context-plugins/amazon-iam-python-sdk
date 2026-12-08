from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AccessDetail(SdkBaseModel):
    service_name: str = Field(alias="ServiceName")
    """The name of the service in which access was attempted."""

    service_namespace: str = Field(alias="ServiceNamespace")
    """The namespace of the service in which access was attempted. To learn the service namespace of a service, see
    Actions, resources, and condition keys for Amazon Web Services services in the Service Authorization Reference.
    Choose the name of the service to view details for that service. In the first paragraph, find the service prefix.
    For example, (service prefix: a4b). For more information about service namespaces, see Amazon Web Services service
    namespaces in the Amazon Web Services General Reference."""

    region: Optional[str] = Field(default=UNSET, alias="Region")
    """The Region where the last service access attempt occurred. This field is null if no principals in the reported
    Organizations entity attempted to access the service within the tracking period."""

    entity_path: Optional[str] = Field(default=UNSET, alias="EntityPath")
    """The path of the Organizations entity (root, organizational unit, or account) from which an authenticated
    principal last attempted to access the service. Amazon Web Services does not report unauthenticated requests. This
    field is null if no principals (IAM users, IAM roles, or root user) in the reported Organizations entity attempted
    to access the service within the tracking period."""

    last_authenticated_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastAuthenticatedTime")
    """The date and time, in ISO 8601 date-time format, when an authenticated principal most recently attempted to
    access the service. Amazon Web Services does not report unauthenticated requests. This field is null if no
    principals in the reported Organizations entity attempted to access the service within the tracking period."""

    total_authenticated_entities: Optional[int] = Field(default=UNSET, alias="TotalAuthenticatedEntities")
    """The number of accounts with authenticated principals (root user, IAM users, and IAM roles) that attempted to
    access the service in the tracking period."""


class AccessDetailDict(TypedDict):
    service_name: str
    service_namespace: str
    region: NotRequired[str]
    entity_path: NotRequired[str]
    last_authenticated_time: NotRequired[RFC3339DateTime]
    total_authenticated_entities: NotRequired[int]
