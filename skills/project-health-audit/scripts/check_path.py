"""Read-only local project-path probe. No file contents are opened."""
import argparse
import json
import stat
from pathlib import Path

def inspect(root_raw, target_raw):
    root = Path(root_raw)
    def result(status, **details):
        return {"status": status, "root": root_raw, "target": target_raw, **details}

    if not root.is_absolute():
        return result("invalid_root")
    try:
        root = root.resolve(strict=True)
        if not stat.S_ISDIR(root.stat().st_mode):
            return result("invalid_root")
    except FileNotFoundError:
        return result("root_unavailable")
    except (OSError, RuntimeError, ValueError):
        return result("access_unverified")

    target = Path(target_raw)
    if not target.is_absolute():
        if target.anchor:
            return result("out_of_scope")
        target = root / target
    try:
        candidate = target.resolve(strict=False)
        if not candidate.is_relative_to(root):
            return result("out_of_scope")
        mode = candidate.stat().st_mode
        kind = "directory" if stat.S_ISDIR(mode) else "file" if stat.S_ISREG(mode) else "other"
        return result("exists", resolved=str(candidate), kind=kind)
    except (FileNotFoundError, NotADirectoryError):
        return result("missing_at_path")
    except (OSError, RuntimeError, ValueError):
        return result("access_unverified")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True)
    parser.add_argument("--target", required=True)
    args = parser.parse_args()
    print(json.dumps(inspect(args.root, args.target), ensure_ascii=True))
