from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.internal_server_exception import InternalServerException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.throttling_exception import ThrottlingException
from ..models.unauthorized_exception import UnauthorizedException
from ..models.validation_exception import ValidationException

ListSubscriptionRequests2ErrorBody: TypeAlias = (
    ValidationException
    | UnauthorizedException
    | AccessDeniedException
    | ResourceNotFoundException
    | ThrottlingException
    | InternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _ListSubscriptionRequests2Error:
    def map(self, status_code: int, content: bytes) -> ListSubscriptionRequests2ErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 401:
                return decode_json[UnauthorizedException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


list_subscription_requests2_error_mapper: Final[
    ErrorMapper[ListSubscriptionRequests2ErrorBody]
] = _ListSubscriptionRequests2Error()
