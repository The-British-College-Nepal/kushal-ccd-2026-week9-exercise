import json


def calculate(a: float, b: float, op: str) -> float:
    """Compute arithmetic operation on a and b."""
    normalized = (op or "").strip().lower()
    if normalized == "add":
        return a + b
    if normalized in ("sub", "subtract"):
        return a - b
    if normalized in ("mul", "multiply"):
        return a * b
    if normalized in ("div", "divide"):
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
    raise ValueError(f"Unsupported operation: {op}")


def lambda_handler(event, context):
    """Handle API Gateway proxy events for GET query, POST JSON body, and GET path parameters."""
    headers = {"Content-Type": "application/json"}
    params = {}

    if isinstance(event, dict):
        query_params = event.get("queryStringParameters")
        path_params = event.get("pathParameters")
        raw_body = event.get("body")

        if raw_body:
            try:
                body_data = json.loads(raw_body) if isinstance(raw_body, str) else raw_body
            except (json.JSONDecodeError, TypeError) as exc:
                return {
                    "statusCode": 400,
                    "headers": headers,
                    "body": json.dumps({"error": f"Invalid JSON body: {exc}"}),
                }
            if isinstance(body_data, dict):
                params.update(body_data)
        if isinstance(query_params, dict):
            params.update(query_params)
        if isinstance(path_params, dict):
            params.update(path_params)

    if any(params.get(k) is None for k in ("a", "b", "op")):
        return {
            "statusCode": 400,
            "headers": headers,
            "body": json.dumps({"error": "Missing required parameters: a, b, op"}),
        }

    try:
        a = float(params["a"])
        b = float(params["b"])
        op = str(params["op"]).strip().lower()
        result = calculate(a, b, op)
    except (ValueError, TypeError) as exc:
        return {
            "statusCode": 400,
            "headers": headers,
            "body": json.dumps({"error": str(exc)}),
        }

    return {
        "statusCode": 200,
        "headers": headers,
        "body": json.dumps({"a": a, "b": b, "op": op, "result": result}),
    }
