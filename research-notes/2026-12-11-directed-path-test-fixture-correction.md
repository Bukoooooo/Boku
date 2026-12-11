# 2026-12-11: Directed-path test fixture correction

The first CI execution of the new directed-path tests exposed a fixture error, not a validator defect: the two new path tests had inherited the shared-etymological membership basis, which intentionally does not require a directed path. The fixtures now explicitly use `derivational_network`, so they exercise the path rule they claim to test.

The next workflow run must pass both the positive multi-anchor path case and the negative unrelated-edge case before this validation change is treated as verified.
