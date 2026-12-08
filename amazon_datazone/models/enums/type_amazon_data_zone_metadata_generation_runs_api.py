from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonDataZoneMetadataGenerationRunsApi(str, Enum):
    """The type of metadata generation run."""

    BUSINESS_DESCRIPTIONS = "BUSINESS_DESCRIPTIONS"
    BUSINESS_NAMES = "BUSINESS_NAMES"
    BUSINESS_GLOSSARY_ASSOCIATIONS = "BUSINESS_GLOSSARY_ASSOCIATIONS"

    __str__ = str.__str__


TypeAmazonDataZoneMetadataGenerationRunsApiOrStr: TypeAlias = Annotated[
    TypeAmazonDataZoneMetadataGenerationRunsApi | str, open_enum_validator(TypeAmazonDataZoneMetadataGenerationRunsApi)
]
