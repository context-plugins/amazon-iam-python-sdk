from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionEnableOrganizationsRootSessionsRequest(SdkBaseModel):
    action: Literal["EnableOrganizationsRootSessions"] = Field(
        default="EnableOrganizationsRootSessions", alias="Action"
    )
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")


class ActionEnableOrganizationsRootSessionsRequestDict(TypedDict):
    action: Literal["EnableOrganizationsRootSessions"]
    version: Literal["2010-05-08"]
