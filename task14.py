def evaluate_expression(expr):
    # calculate math result from string
    try:
        # evaluate math string safely
        return eval(expr, {"__builtins__": None}, {})
    except Exception:
        return "error"