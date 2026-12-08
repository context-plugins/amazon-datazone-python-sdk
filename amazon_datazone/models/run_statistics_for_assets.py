from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RunStatisticsForAssets(SdkBaseModel):
    added: Optional[int] = UNSET
    """The added statistic for the data source run."""

    updated: Optional[int] = UNSET
    """The updated statistic for the data source run."""

    unchanged: Optional[int] = UNSET
    """The unchanged statistic for the data source run."""

    skipped: Optional[int] = UNSET
    """The skipped statistic for the data source run."""

    failed: Optional[int] = UNSET
    """The failed statistic for the data source run."""


class RunStatisticsForAssetsDict(TypedDict):
    added: NotRequired[int]
    updated: NotRequired[int]
    unchanged: NotRequired[int]
    skipped: NotRequired[int]
    failed: NotRequired[int]
