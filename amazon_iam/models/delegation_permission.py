from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy_parameter import PolicyParameter, PolicyParameterDict


class DelegationPermission(SdkBaseModel):
    policy_template_arn: Optional[str] = Field(default=UNSET, alias="PolicyTemplateArn")
    """This ARN maps to a pre-registered policy content for this partner. See the partner onboarding documentation to
    understand how to create a delegation template."""

    parameters: Optional[list[PolicyParameter]] = Field(default=UNSET, alias="Parameters")
    """A list of policy parameters that define the scope and constraints of the delegated permissions."""


class DelegationPermissionDict(TypedDict):
    policy_template_arn: NotRequired[str]
    parameters: NotRequired[list[PolicyParameterDict]]
