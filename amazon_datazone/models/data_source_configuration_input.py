from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .glue_run_configuration_input import GlueRunConfigurationInput, GlueRunConfigurationInputDict
from .redshift_run_configuration_input import RedshiftRunConfigurationInput, RedshiftRunConfigurationInputDict
from .sage_maker_run_configuration_input import SageMakerRunConfigurationInput, SageMakerRunConfigurationInputDict


class DataSourceConfigurationInput(SdkBaseModel):
    """Exactly one member is set."""

    glue_run_configuration: Optional[GlueRunConfigurationInput] = Field(default=UNSET, alias="glueRunConfiguration")
    redshift_run_configuration: Optional[RedshiftRunConfigurationInput] = Field(
        default=UNSET, alias="redshiftRunConfiguration"
    )
    sage_maker_run_configuration: Optional[SageMakerRunConfigurationInput] = Field(
        default=UNSET, alias="sageMakerRunConfiguration"
    )


class DataSourceConfigurationInputDict(TypedDict):
    glue_run_configuration: NotRequired[GlueRunConfigurationInputDict]
    redshift_run_configuration: NotRequired[RedshiftRunConfigurationInputDict]
    sage_maker_run_configuration: NotRequired[SageMakerRunConfigurationInputDict]
