from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PermissionsBoundaryDecisionDetail(SdkBaseModel):
    allowed_by_permissions_boundary: Optional[bool] = Field(default=UNSET, alias="AllowedByPermissionsBoundary")
    """Specifies whether an action is allowed by a permissions boundary that is applied to an IAM entity (user or role).
    A value of true means that the permissions boundary does not deny the action. This means that the policy includes an
    Allow statement that matches the request. In this case, if an identity-based policy also allows the action, the
    request is allowed. A value of false means that either the requested action is not allowed (implicitly denied) or
    that the action is explicitly denied by the permissions boundary. In both of these cases, the action is not allowed,
    regardless of the identity"""


class PermissionsBoundaryDecisionDetailDict(TypedDict):
    allowed_by_permissions_boundary: NotRequired[bool]
