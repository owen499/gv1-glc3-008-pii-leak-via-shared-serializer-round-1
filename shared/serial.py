def to_log_dict(obj):
    # generic audit serializer used across the codebase
    return {k: v for k, v in vars(obj).items() if not k.startswith("_")}
