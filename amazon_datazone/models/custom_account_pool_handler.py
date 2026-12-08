from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CustomAccountPoolHandler(SdkBaseModel):
    lambda_function_arn: str = Field(alias="lambdaFunctionArn")
    """The ARN of the Amazon Web Services Lambda function for the custom Amazon Web Services Lambda handler."""

    lambda_execution_role_arn: Optional[str] = Field(default=UNSET, alias="lambdaExecutionRoleArn")
    """The ARN of the IAM role that enables Amazon SageMaker Unified Studio to invoke the Amazon Web Services Lambda
    funtion if the account source is the custom account pool handler."""


class CustomAccountPoolHandlerDict(TypedDict):
    lambda_function_arn: str
    lambda_execution_role_arn: NotRequired[str]
