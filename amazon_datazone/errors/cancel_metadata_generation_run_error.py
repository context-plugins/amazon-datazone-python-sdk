from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.conflict_exception import ConflictException
from ..models.internal_server_exception import InternalServerException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.throttling_exception import ThrottlingException
from ..models.unauthorized_exception import UnauthorizedException
from ..models.validation_exception import ValidationException

CancelMetadataGenerationRunErrorBody: TypeAlias = (
    ValidationException
    | UnauthorizedException
    | AccessDeniedException
    | ResourceNotFoundException
    | ConflictException
    | ThrottlingException
    | InternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CancelMetadataGenerationRunError:
    def map(self, status_code: int, content: bytes) -> CancelMetadataGenerationRunErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 401:
                return decode_json[UnauthorizedException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 409:
                return decode_json[ConflictException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


cancel_metadata_generation_run_error_mapper: Final[
    ErrorMapper[CancelMetadataGenerationRunErrorBody]
] = _CancelMetadataGenerationRunError()
