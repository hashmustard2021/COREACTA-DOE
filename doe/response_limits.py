def response_suffix(name):
    return "%" if response_limits(name) == (0, 100) else ""


def response_label(name):
    label = name or "측정 결과"
    return f"{label} (%)" if response_suffix(name) and "%" not in label else label


def response_limits(name):
    normalized = (name or "").strip().lower()
    if normalized in {"yield", "수율", "수율 (%)", "yield (%)"}:
        return 0, 100
    if normalized in {"휘도", "luminance", "점도", "viscosity", "용량", "capacity"}:
        return 0, None
    return None, None


def clamp_response(value, name):
    low, high = response_limits(name)
    result = float(value)
    if low is not None:
        result = max(result, low)
    if high is not None:
        result = min(result, high)
    return result
