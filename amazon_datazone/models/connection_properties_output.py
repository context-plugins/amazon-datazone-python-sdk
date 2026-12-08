from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .amazon_q_properties_output import AmazonQPropertiesOutput, AmazonQPropertiesOutputDict
from .athena_properties_output import AthenaPropertiesOutput, AthenaPropertiesOutputDict
from .git_properties_output import GitPropertiesOutput, GitPropertiesOutputDict
from .glue_properties_output import GluePropertiesOutput, GluePropertiesOutputDict
from .hyper_pod_properties_output import HyperPodPropertiesOutput, HyperPodPropertiesOutputDict
from .iam_properties_output import IamPropertiesOutput, IamPropertiesOutputDict
from .lakehouse_properties_output import LakehousePropertiesOutput, LakehousePropertiesOutputDict
from .mlflow_properties_output import MlflowPropertiesOutput, MlflowPropertiesOutputDict
from .redshift_properties_output import RedshiftPropertiesOutput, RedshiftPropertiesOutputDict
from .s3_properties_output import S3PropertiesOutput, S3PropertiesOutputDict
from .snowflake_properties_output import SnowflakePropertiesOutput, SnowflakePropertiesOutputDict
from .spark_emr_properties_output import SparkEmrPropertiesOutput, SparkEmrPropertiesOutputDict
from .spark_glue_properties_output import SparkGluePropertiesOutput, SparkGluePropertiesOutputDict
from .vpc_properties_output import VpcPropertiesOutput, VpcPropertiesOutputDict
from .workflows_mwaa_properties_output import WorkflowsMwaaPropertiesOutput, WorkflowsMwaaPropertiesOutputDict


class ConnectionPropertiesOutput(SdkBaseModel):
    """Exactly one member is set."""

    athena_properties: Optional[AthenaPropertiesOutput] = Field(default=UNSET, alias="athenaProperties")
    glue_properties: Optional[GluePropertiesOutput] = Field(default=UNSET, alias="glueProperties")
    hyper_pod_properties: Optional[HyperPodPropertiesOutput] = Field(default=UNSET, alias="hyperPodProperties")
    iam_properties: Optional[IamPropertiesOutput] = Field(default=UNSET, alias="iamProperties")
    redshift_properties: Optional[RedshiftPropertiesOutput] = Field(default=UNSET, alias="redshiftProperties")
    spark_emr_properties: Optional[SparkEmrPropertiesOutput] = Field(default=UNSET, alias="sparkEmrProperties")
    spark_glue_properties: Optional[SparkGluePropertiesOutput] = Field(default=UNSET, alias="sparkGlueProperties")
    s3_properties: Optional[S3PropertiesOutput] = Field(default=UNSET, alias="s3Properties")
    snowflake_properties: Optional[SnowflakePropertiesOutput] = Field(default=UNSET, alias="snowflakeProperties")
    amazon_q_properties: Optional[AmazonQPropertiesOutput] = Field(default=UNSET, alias="amazonQProperties")
    mlflow_properties: Optional[MlflowPropertiesOutput] = Field(default=UNSET, alias="mlflowProperties")
    workflows_mwaa_properties: Optional[WorkflowsMwaaPropertiesOutput] = Field(
        default=UNSET, alias="workflowsMwaaProperties"
    )
    workflows_serverless_properties: Optional[dict[str, Any]] = Field(
        default=UNSET, alias="workflowsServerlessProperties"
    )
    lakehouse_properties: Optional[LakehousePropertiesOutput] = Field(default=UNSET, alias="lakehouseProperties")
    vpc_properties: Optional[VpcPropertiesOutput] = Field(default=UNSET, alias="vpcProperties")
    git_properties: Optional[GitPropertiesOutput] = Field(default=UNSET, alias="gitProperties")


class ConnectionPropertiesOutputDict(TypedDict):
    athena_properties: NotRequired[AthenaPropertiesOutputDict]
    glue_properties: NotRequired[GluePropertiesOutputDict]
    hyper_pod_properties: NotRequired[HyperPodPropertiesOutputDict]
    iam_properties: NotRequired[IamPropertiesOutputDict]
    redshift_properties: NotRequired[RedshiftPropertiesOutputDict]
    spark_emr_properties: NotRequired[SparkEmrPropertiesOutputDict]
    spark_glue_properties: NotRequired[SparkGluePropertiesOutputDict]
    s3_properties: NotRequired[S3PropertiesOutputDict]
    snowflake_properties: NotRequired[SnowflakePropertiesOutputDict]
    amazon_q_properties: NotRequired[AmazonQPropertiesOutputDict]
    mlflow_properties: NotRequired[MlflowPropertiesOutputDict]
    workflows_mwaa_properties: NotRequired[WorkflowsMwaaPropertiesOutputDict]
    workflows_serverless_properties: NotRequired[dict[str, Any]]
    lakehouse_properties: NotRequired[LakehousePropertiesOutputDict]
    vpc_properties: NotRequired[VpcPropertiesOutputDict]
    git_properties: NotRequired[GitPropertiesOutputDict]
