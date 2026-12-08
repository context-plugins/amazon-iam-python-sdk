from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OrderedOrganizationPolicyType(SdkBaseModel):
    service_control_policy_input_list: Optional[list[str]] = Field(default=UNSET, alias="ServiceControlPolicyInputList")
    """A list of SCP documents that apply at this level of the Organizations hierarchy. Each document is specified as a
    string containing the complete, valid JSON text of an SCP."""


class OrderedOrganizationPolicyTypeDict(TypedDict):
    service_control_policy_input_list: NotRequired[list[str]]
