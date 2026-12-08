from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_error_model import AttributeErrorModel, AttributeErrorModelDict
from .batch_put_attribute_output import BatchPutAttributeOutput, BatchPutAttributeOutputDict


class BatchPutAttributesMetadataOutput(SdkBaseModel):
    errors: Optional[list[AttributeErrorModel]] = UNSET
    """The errors generated when the BatchPutAttributeMetadata action is invoked."""

    attributes: Optional[list[BatchPutAttributeOutput]] = UNSET
    """The results of the BatchPutAttributeMetadata action."""


class BatchPutAttributesMetadataOutputDict(TypedDict):
    errors: NotRequired[list[AttributeErrorModelDict]]
    attributes: NotRequired[list[BatchPutAttributeOutputDict]]
