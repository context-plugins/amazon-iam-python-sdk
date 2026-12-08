from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteAccountAliasRequest(SdkBaseModel):
    account_alias: str = Field(alias="AccountAlias")
    """The name of the account alias to delete. This parameter allows (through its regex pattern) a string of characters
    consisting of lowercase letters, digits, and dashes. You cannot start or finish with a dash, nor can you have two
    dashes in a row."""


class DeleteAccountAliasRequestDict(TypedDict):
    account_alias: str
