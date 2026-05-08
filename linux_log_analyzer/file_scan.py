import os

def scan_files(path, suffixes, recursive=False):
    """
    Scan files in target directory.
    Args:
        path (str): The target directory.
        suffixes (list[str]): The suffixes of files to be scanned.
        recursive (bool): Whether to scan files recursively.
    Returns:
        list[str]: Matched file paths.
    """
    normalized_suffixes = []

    for suffix in suffixes:
        if not suffix.startswith("."):
            suffix = "." + suffix

        normalized_suffixes.append(suffix)
    if not os.path.exists(path):
        raise ValueError("路径不存在")

    if not os.path.isdir(path):
        raise ValueError("路径不是目录")
    
    result = []

    if recursive:
        for root, _, files in os.walk(path):
            for f in files:
                if any(
                    f.lower().endswith(suffix.lower()) 
                    for suffix in normalized_suffixes
                    ):
                        result.append(os.path.join(root, f))
        return result

    files = sorted(os.listdir(path))

    for f in files:
        if any(
            f.lower().endswith(suffix.lower()) 
            for suffix in normalized_suffixes
            ):
            result.append(os.path.join(path, f))

    return result