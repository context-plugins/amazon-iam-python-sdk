from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListServerCertificateTagsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListServerCertificateTagsError:
    def map(self, status_code: int, content: bytes) -> ListServerCertificateTagsErrorBody:
        match status_code:
            case 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_server_certificate_tags_error_mapper: Final[
    ErrorMapper[ListServerCertificateTagsErrorBody]
] = _ListServerCertificateTagsError()
