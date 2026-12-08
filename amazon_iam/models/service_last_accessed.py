from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .tracked_action_last_accessed import TrackedActionLastAccessed, TrackedActionLastAccessedDict


class ServiceLastAccessed(SdkBaseModel):
    service_name: str = Field(alias="ServiceName")
    """The name of the service in which access was attempted."""

    last_authenticated: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastAuthenticated")
    """The date and time, in ISO 8601 date-time format, when an authenticated entity most recently attempted to access
    the service. Amazon Web Services does not report unauthenticated requests. This field is null if no IAM entities
    attempted to access the service within the tracking period."""

    service_namespace: str = Field(alias="ServiceNamespace")
    """The namespace of the service in which access was attempted. To learn the service namespace of a service, see
    Actions, resources, and condition keys for Amazon Web Services services in the Service Authorization Reference.
    Choose the name of the service to view details for that service. In the first paragraph, find the service prefix.
    For example, (service prefix: a4b). For more information about service namespaces, see Amazon Web Services Service
    Namespaces in the Amazon Web Services General Reference."""

    last_authenticated_entity: Optional[str] = Field(default=UNSET, alias="LastAuthenticatedEntity")
    """The ARN of the authenticated entity (user or role) that last attempted to access the service. Amazon Web Services
    does not report unauthenticated requests. This field is null if no IAM entities attempted to access the service
    within the tracking period."""

    last_authenticated_region: Optional[str] = Field(default=UNSET, alias="LastAuthenticatedRegion")
    """The Region from which the authenticated entity (user or role) last attempted to access the service. Amazon Web
    Services does not report unauthenticated requests. This field is null if no IAM entities attempted to access the
    service within the tracking period."""

    total_authenticated_entities: Optional[int] = Field(default=UNSET, alias="TotalAuthenticatedEntities")
    """The total number of authenticated principals (root user, IAM users, or IAM roles) that have attempted to access
    the service. This field is null if no principals attempted to access the service within the tracking period."""

    tracked_actions_last_accessed: Optional[list[TrackedActionLastAccessed]] = Field(
        default=UNSET, alias="TrackedActionsLastAccessed"
    )
    """An object that contains details about the most recent attempt to access a tracked action within the service. This
    field is null if there no tracked actions or if the principal did not use the tracked actions within the tracking
    period. This field is also null if the report was generated at the service level and not the action level. For more
    information, see the Granularity field in GenerateServiceLastAccessedDetails."""


class ServiceLastAccessedDict(TypedDict):
    service_name: str
    last_authenticated: NotRequired[RFC3339DateTime]
    service_namespace: str
    last_authenticated_entity: NotRequired[str]
    last_authenticated_region: NotRequired[str]
    total_authenticated_entities: NotRequired[int]
    tracked_actions_last_accessed: NotRequired[list[TrackedActionLastAccessedDict]]
