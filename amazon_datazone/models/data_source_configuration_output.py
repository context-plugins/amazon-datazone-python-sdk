from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .glue_run_configuration_output import GlueRunConfigurationOutput, GlueRunConfigurationOutputDict
from .redshift_run_configuration_output import RedshiftRunConfigurationOutput, RedshiftRunConfigurationOutputDict
from .sage_maker_run_configuration_output import SageMakerRunConfigurationOutput, SageMakerRunConfigurationOutputDict


class DataSourceConfigurationOutput(SdkBaseModel):
    """Exactly one member is set."""

    glue_run_configuration: Optional[GlueRunConfigurationOutput] = Field(default=UNSET, alias="glueRunConfiguration")
    redshift_run_configuration: Optional[RedshiftRunConfigurationOutput] = Field(
        default=UNSET, alias="redshiftRunConfiguration"
    )
    sage_maker_run_configuration: Optional[SageMakerRunConfigurationOutput] = Field(
        default=UNSET, alias="sageMakerRunConfiguration"
    )


class DataSourceConfigurationOutputDict(TypedDict):
    glue_run_configuration: NotRequired[GlueRunConfigurationOutputDict]
    redshift_run_configuration: NotRequired[RedshiftRunConfigurationOutputDict]
    sage_maker_run_configuration: NotRequired[SageMakerRunConfigurationOutputDict]
