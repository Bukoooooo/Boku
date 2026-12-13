"""Guard research outputs against overwriting protected input files."""
from __future__ import annotations
from pathlib import Path


def ensure_distinct_output_path(output: str | Path, protected: list[str | Path]) -> Path:
    """Resolve an output path and reject direct, symlink, or hard-link aliases."""
    output_path = Path(output).resolve()
    protected_paths = [Path(item).resolve() for item in protected]
    if output_path in protected_paths:
        raise ValueError("output path must not resolve to a protected input")
    if output_path.exists():
        for protected_path in protected_paths:
            if protected_path.exists() and output_path.samefile(protected_path):
                raise ValueError("output path must not refer to a protected input file")
    return output_path


def ensure_distinct_output_paths(outputs: list[str | Path], protected: list[str | Path]) -> list[Path]:
    """Validate multiple outputs against protected inputs and one another."""
    paths = [Path(item) for item in outputs]
    checked = []
    for index, path in enumerate(paths):
        other_outputs = paths[:index] + paths[index + 1:]
        checked.append(ensure_distinct_output_path(path, [*protected, *other_outputs]))
    return checked
