from aws_cdk import (
    Stack,
    Duration,
    aws_lambda as _lambda
)

from constructs import Construct

from aws_cdk.aws_lambda_python_alpha import PythonFunction

class LambdaCdkDemoStack(Stack):
    def __init__(self, scope:Construct, construct_id:str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        my_lambda = PythonFunction(
            self,
            "MyLambda",
            entry = "lambda",
            index = "lambda_function.py",
            handler = "lambda_handler",
            runtime = _lambda.Runtime.PYTHON_3_12,
            timeout = Duration.seconds(30),
            memory_size = 512
        )