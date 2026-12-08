from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_error_model import AttributeErrorModel, AttributeErrorModelDict
from .batch_get_attribute_output import BatchGetAttributeOutput, BatchGetAttributeOutputDict


class BatchGetAttributesMetadataOutput(SdkBaseModel):
    attributes: Optional[list[BatchGetAttributeOutput]] = UNSET
    """The results of the BatchGetAttributesMetadata action."""

    errors: list[AttributeErrorModel]
    """The errors generated when the BatchGetAttributesMetadata action is invoked."""


class BatchGetAttributesMetadataOutputDict(TypedDict):
    attributes: NotRequired[list[BatchGetAttributeOutputDict]]
    errors: list[AttributeErrorModelDict]
