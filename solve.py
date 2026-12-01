"""Readiness smoke fixture: one bounded integer variable, one solver request."""
import httpx

SOLVER_API_URL = "http://solver-api:5000"
PROBLEM_TYPE = "milp"


def solve(inputs: dict) -> dict:
    cap = inputs.get("cap", 4)
    if not isinstance(cap, int) or isinstance(cap, bool) or cap < 0 or cap > 10:
        raise ValueError("cap must be an integer from 0 to 10")
    body = {
        "variables": {"x": {"type": "integer", "lb": 0, "ub": 10}},
        "constraints": [{"name": "capacity", "coeffs": {"x": 1}, "sense": "<=", "rhs": cap}],
        "objective": {"coeffs": {"x": 3}, "sense": "maximize"},
        "parameters": {"time_limit": 1},
    }
    url = SOLVER_API_URL.split("?")[0] + "?problem_type=milp"
    response = httpx.post(url, json=body, timeout=10)
    response.raise_for_status()
    return response.json()
