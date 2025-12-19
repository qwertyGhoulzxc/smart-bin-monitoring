def load_env(file_path=".env") -> dict:
    """
    Loads .env variables

    Args (str): file path to .env
    """
    config = {}
    try:
        with open(file_path, "r") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#"):
                    key, val = line.split("=", 1)
                    config[key] = val
    except OSError:
        print("Env file not found")
    return config
