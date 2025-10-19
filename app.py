#!/usr/bin/env python3
import os

import aws_cdk as cdk

from sales_datamart_project1.sales_datamart_project1_stack import LambdaStack

app = cdk.App()
LambdaStack(app,"LambdaStack")

app.synth()
