# Week 9 AWS Lambda & API Gateway Deployment Evidence

Fill out every field below after deploying `lambda_function.py` to **AWS Lambda (Python 3.12)**, connecting **Amazon API Gateway**, testing live, and deleting the API & Lambda function.

- **Student Name:** Kushal Timalsena
- **Student ID:** 7576188
- **AWS Region:** ap-southeast-2
- **Lambda Function Name:** ccd-calculator-lambda (`arn:aws:lambda:ap-southeast-2:238596896491:function:ccd-calculator-lambda`)
- **API Gateway Invoke URL:** https://j7q44231r6.execute-api.ap-southeast-2.amazonaws.com
- **Cleanup Confirmed (API Gateway & Lambda Deleted):** Yes (deleted HTTP API `j7q44231r6`, Lambda function `ccd-calculator-lambda`, and IAM role `ccd-calculator-lambda-role`)

## Reflection & Observations
1. **Live `curl` Commands & Responses:**
   - `curl "https://j7q44231r6.execute-api.ap-southeast-2.amazonaws.com/calc?a=12&b=8&op=add"` -> `{"a": 12.0, "b": 8.0, "op": "add", "result": 20.0}`
   - `curl -X POST "https://j7q44231r6.execute-api.ap-southeast-2.amazonaws.com/calc" -H "Content-Type: application/json" -d '{"a": 15, "b": 3, "op": "div"}'` -> `{"a": 15.0, "b": 3.0, "op": "div", "result": 5.0}`
   - `curl "https://j7q44231r6.execute-api.ap-southeast-2.amazonaws.com/mul/6/7"` -> `{"a": 6.0, "b": 7.0, "op": "mul", "result": 42.0}`
   - `curl "https://j7q44231r6.execute-api.ap-southeast-2.amazonaws.com/calc?a=10&b=0&op=div"` -> `{"error": "Cannot divide by zero"}` (`HTTP 400`)
2. **Lambda Billing vs. EC2 / Elastic Beanstalk:** EC2 and Elastic Beanstalk bill continuously per running instance-hour even when traffic is zero. AWS Lambda bills strictly per invocation count and execution duration in 1 ms increments (scaled by configured memory, here 128 MB), costing nothing while idle and offering 1 million free requests and 400,000 GB-seconds per month under the Always Free Tier.
3. **IAM Execution Role & Resource Permission:** Two separate IAM controls work together: (a) the Lambda execution role (`ccd-calculator-lambda-role`, trust policy `lambda.amazonaws.com`, managed policy `AWSLambdaBasicExecutionRole`) lets Lambda write execution logs to CloudWatch Logs; (b) a resource-based permission (`aws lambda add-permission` granting `lambda:InvokeFunction` to principal `apigateway.amazonaws.com` scoped to `arn:aws:execute-api:ap-southeast-2:238596896491:j7q44231r6/*/*`) authorizes API Gateway to invoke the function.
4. **Cold Starts in FaaS:** A cold start occurs when AWS Lambda must provision a new execution environment, download the deployment package, start the Python 3.12 runtime, and initialize module-level code before running `lambda_handler`. Cold starts matter most for latency-sensitive synchronous APIs with sporadic traffic or heavy runtimes/dependencies (like Java Spring), whereas a lightweight pure-Python function like `ccd-calculator-lambda` starts in tens of milliseconds.
5. **Cleanup Verification:** Confirmed deletion of HTTP API `j7q44231r6` via `aws apigatewayv2 delete-api`, deletion of `ccd-calculator-lambda` via `aws lambda delete-function` (HTTP 204), and detachment/deletion of `ccd-calculator-lambda-role`, leaving zero lingering Week 9 serverless resources.
