from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .amazon_q_properties_patch import AmazonQPropertiesPatch, AmazonQPropertiesPatchDict
from .athena_properties_patch import AthenaPropertiesPatch, AthenaPropertiesPatchDict
from .git_properties_patch import GitPropertiesPatch, GitPropertiesPatchDict
from .glue_properties_patch import GluePropertiesPatch, GluePropertiesPatchDict
from .iam_properties_patch import IamPropertiesPatch, IamPropertiesPatchDict
from .lakehouse_properties_patch import LakehousePropertiesPatch, LakehousePropertiesPatchDict
from .mlflow_properties_patch import MlflowPropertiesPatch, MlflowPropertiesPatchDict
from .redshift_properties_patch import RedshiftPropertiesPatch, RedshiftPropertiesPatchDict
from .s3_properties_patch import S3PropertiesPatch, S3PropertiesPatchDict
from .snowflake_properties_patch import SnowflakePropertiesPatch, SnowflakePropertiesPatchDict
from .spark_emr_properties_patch import SparkEmrPropertiesPatch, SparkEmrPropertiesPatchDict
from .vpc_properties_patch import VpcPropertiesPatch, VpcPropertiesPatchDict


class ConnectionPropertiesPatch(SdkBaseModel):
    """Exactly one member is set."""

    athena_properties: Optional[AthenaPropertiesPatch] = Field(default=UNSET, alias="athenaProperties")
    glue_properties: Optional[GluePropertiesPatch] = Field(default=UNSET, alias="glueProperties")
    iam_properties: Optional[IamPropertiesPatch] = Field(default=UNSET, alias="iamProperties")
    redshift_properties: Optional[RedshiftPropertiesPatch] = Field(default=UNSET, alias="redshiftProperties")
    spark_emr_properties: Optional[SparkEmrPropertiesPatch] = Field(default=UNSET, alias="sparkEmrProperties")
    s3_properties: Optional[S3PropertiesPatch] = Field(default=UNSET, alias="s3Properties")
    snowflake_properties: Optional[SnowflakePropertiesPatch] = Field(default=UNSET, alias="snowflakeProperties")
    amazon_q_properties: Optional[AmazonQPropertiesPatch] = Field(default=UNSET, alias="amazonQProperties")
    mlflow_properties: Optional[MlflowPropertiesPatch] = Field(default=UNSET, alias="mlflowProperties")
    lakehouse_properties: Optional[LakehousePropertiesPatch] = Field(default=UNSET, alias="lakehouseProperties")
    vpc_properties: Optional[VpcPropertiesPatch] = Field(default=UNSET, alias="vpcProperties")
    git_properties: Optional[GitPropertiesPatch] = Field(default=UNSET, alias="gitProperties")


class ConnectionPropertiesPatchDict(TypedDict):
    athena_properties: NotRequired[AthenaPropertiesPatchDict]
    glue_properties: NotRequired[GluePropertiesPatchDict]
    iam_properties: NotRequired[IamPropertiesPatchDict]
    redshift_properties: NotRequired[RedshiftPropertiesPatchDict]
    spark_emr_properties: NotRequired[SparkEmrPropertiesPatchDict]
    s3_properties: NotRequired[S3PropertiesPatchDict]
    snowflake_properties: NotRequired[SnowflakePropertiesPatchDict]
    amazon_q_properties: NotRequired[AmazonQPropertiesPatchDict]
    mlflow_properties: NotRequired[MlflowPropertiesPatchDict]
    lakehouse_properties: NotRequired[LakehousePropertiesPatchDict]
    vpc_properties: NotRequired[VpcPropertiesPatchDict]
    git_properties: NotRequired[GitPropertiesPatchDict]
