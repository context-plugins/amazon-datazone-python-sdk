from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .spark_glue_args import SparkGlueArgs, SparkGlueArgsDict


class SparkGluePropertiesInput(SdkBaseModel):
    additional_args: Optional[SparkGlueArgs] = Field(default=UNSET, alias="additionalArgs")
    glue_connection_name: Optional[str] = Field(default=UNSET, alias="glueConnectionName")
    """The Amazon Web Services Glue connection name in the Spark Amazon Web Services Glue properties. Specify either
    glueConnectionName or glueConnectionNames, but not both."""

    glue_connection_names: Optional[list[str]] = Field(default=UNSET, alias="glueConnectionNames")
    """The Amazon Web Services Glue connection names in the Spark Amazon Web Services Glue properties. Specify either
    glueConnectionName or glueConnectionNames, but not both."""

    glue_version: Optional[str] = Field(default=UNSET, alias="glueVersion")
    """The Amazon Web Services Glue version in the Spark Amazon Web Services Glue properties."""

    idle_timeout: Optional[int] = Field(default=UNSET, alias="idleTimeout")
    """The idle timeout in the Spark Amazon Web Services Glue properties."""

    java_virtual_env: Optional[str] = Field(default=UNSET, alias="javaVirtualEnv")
    """The Java virtual env in the Spark Amazon Web Services Glue properties."""

    number_of_workers: Optional[int] = Field(default=UNSET, alias="numberOfWorkers")
    """The number of workers in the Spark Amazon Web Services Glue properties."""

    python_virtual_env: Optional[str] = Field(default=UNSET, alias="pythonVirtualEnv")
    """The Python virtual env in the Spark Amazon Web Services Glue properties."""

    worker_type: Optional[str] = Field(default=UNSET, alias="workerType")
    """The worker type in the Spark Amazon Web Services Glue properties."""


class SparkGluePropertiesInputDict(TypedDict):
    additional_args: NotRequired[SparkGlueArgsDict]
    glue_connection_name: NotRequired[str]
    glue_connection_names: NotRequired[list[str]]
    glue_version: NotRequired[str]
    idle_timeout: NotRequired[int]
    java_virtual_env: NotRequired[str]
    number_of_workers: NotRequired[int]
    python_virtual_env: NotRequired[str]
    worker_type: NotRequired[str]
