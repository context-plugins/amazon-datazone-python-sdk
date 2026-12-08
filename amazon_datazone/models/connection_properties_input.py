from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .amazon_q_properties_input import AmazonQPropertiesInput, AmazonQPropertiesInputDict
from .athena_properties_input import AthenaPropertiesInput, AthenaPropertiesInputDict
from .git_properties_input import GitPropertiesInput, GitPropertiesInputDict
from .glue_properties_input import GluePropertiesInput, GluePropertiesInputDict
from .hyper_pod_properties_input import HyperPodPropertiesInput, HyperPodPropertiesInputDict
from .iam_properties_input import IamPropertiesInput, IamPropertiesInputDict
from .lakehouse_properties_input import LakehousePropertiesInput, LakehousePropertiesInputDict
from .mlflow_properties_input import MlflowPropertiesInput, MlflowPropertiesInputDict
from .redshift_properties_input import RedshiftPropertiesInput, RedshiftPropertiesInputDict
from .s3_properties_input import S3PropertiesInput, S3PropertiesInputDict
from .snowflake_properties_input import SnowflakePropertiesInput, SnowflakePropertiesInputDict
from .spark_emr_properties_input import SparkEmrPropertiesInput, SparkEmrPropertiesInputDict
from .spark_glue_properties_input import SparkGluePropertiesInput, SparkGluePropertiesInputDict
from .vpc_properties_input import VpcPropertiesInput, VpcPropertiesInputDict
from .workflows_mwaa_properties_input import WorkflowsMwaaPropertiesInput, WorkflowsMwaaPropertiesInputDict


class ConnectionPropertiesInput(SdkBaseModel):
    """Exactly one member is set."""

    athena_properties: Optional[AthenaPropertiesInput] = Field(default=UNSET, alias="athenaProperties")
    glue_properties: Optional[GluePropertiesInput] = Field(default=UNSET, alias="glueProperties")
    hyper_pod_properties: Optional[HyperPodPropertiesInput] = Field(default=UNSET, alias="hyperPodProperties")
    iam_properties: Optional[IamPropertiesInput] = Field(default=UNSET, alias="iamProperties")
    redshift_properties: Optional[RedshiftPropertiesInput] = Field(default=UNSET, alias="redshiftProperties")
    spark_emr_properties: Optional[SparkEmrPropertiesInput] = Field(default=UNSET, alias="sparkEmrProperties")
    spark_glue_properties: Optional[SparkGluePropertiesInput] = Field(default=UNSET, alias="sparkGlueProperties")
    s3_properties: Optional[S3PropertiesInput] = Field(default=UNSET, alias="s3Properties")
    snowflake_properties: Optional[SnowflakePropertiesInput] = Field(default=UNSET, alias="snowflakeProperties")
    amazon_q_properties: Optional[AmazonQPropertiesInput] = Field(default=UNSET, alias="amazonQProperties")
    mlflow_properties: Optional[MlflowPropertiesInput] = Field(default=UNSET, alias="mlflowProperties")
    workflows_mwaa_properties: Optional[WorkflowsMwaaPropertiesInput] = Field(
        default=UNSET, alias="workflowsMwaaProperties"
    )
    workflows_serverless_properties: Optional[dict[str, Any]] = Field(
        default=UNSET, alias="workflowsServerlessProperties"
    )
    lakehouse_properties: Optional[LakehousePropertiesInput] = Field(default=UNSET, alias="lakehouseProperties")
    vpc_properties: Optional[VpcPropertiesInput] = Field(default=UNSET, alias="vpcProperties")
    git_properties: Optional[GitPropertiesInput] = Field(default=UNSET, alias="gitProperties")


class ConnectionPropertiesInputDict(TypedDict):
    athena_properties: NotRequired[AthenaPropertiesInputDict]
    glue_properties: NotRequired[GluePropertiesInputDict]
    hyper_pod_properties: NotRequired[HyperPodPropertiesInputDict]
    iam_properties: NotRequired[IamPropertiesInputDict]
    redshift_properties: NotRequired[RedshiftPropertiesInputDict]
    spark_emr_properties: NotRequired[SparkEmrPropertiesInputDict]
    spark_glue_properties: NotRequired[SparkGluePropertiesInputDict]
    s3_properties: NotRequired[S3PropertiesInputDict]
    snowflake_properties: NotRequired[SnowflakePropertiesInputDict]
    amazon_q_properties: NotRequired[AmazonQPropertiesInputDict]
    mlflow_properties: NotRequired[MlflowPropertiesInputDict]
    workflows_mwaa_properties: NotRequired[WorkflowsMwaaPropertiesInputDict]
    workflows_serverless_properties: NotRequired[dict[str, Any]]
    lakehouse_properties: NotRequired[LakehousePropertiesInputDict]
    vpc_properties: NotRequired[VpcPropertiesInputDict]
    git_properties: NotRequired[GitPropertiesInputDict]
