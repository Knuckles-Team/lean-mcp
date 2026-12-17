"""What Lean provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.
The ``PROFILE`` block is what the README and the connector page are rendered from.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    ConnectorDeclaration,
)
from scion_sdk.manifest.connector_profile import (
    ConnectorProfile,
    ProfileExample,
    ProfilePurpose,
    ProfileSetting,
)

PROFILE = ConnectorProfile(
    sentence=(
        "Check Lean proofs in your own projects and get a proof receipt, "
        "or list the declarations and dependencies a project defines."
    ),
    asks=(
        "Does the Lean project in my analysis folder still build, and which proofs fail?",
        "Is this statement provable with the proof I wrote: 2 + 2 = 4 by rfl?",
        "List every theorem and lemma in my project and what each one depends on.",
    ),
    example=ProfileExample(
        tool="lean_extract",
        arguments={"project_dir": "my-project"},
        text="Returns the declarations and dependency edges of the project; no file is changed.",
    ),
    purposes=(
        ProfilePurpose(
            purpose="Check proofs",
            can_do="Check a whole project, one file or one declaration, or a bare statement with its proof, and get a proof receipt.",
            tools=("lean_check", "lean_check_statement"),
        ),
        ProfilePurpose(
            purpose="Extract declarations",
            can_do="List the declarations of a project and the dependency edges between them, as read by Lean itself.",
            tools=("lean_extract",),
        ),
    ),
    settings=(
        ProfileSetting(
            name="LEAN_WORKSPACE_ROOT",
            required=True,
            meaning="The directory that holds the Lean projects the connector may check.",
            example="/path/to/lean-projects",
        ),
        ProfileSetting(
            name="LEAN_TIMEOUT_S",
            required=False,
            meaning="Seconds a single check may run before it is stopped.",
        ),
        ProfileSetting(
            name="LAKE_BIN",
            required=False,
            meaning="The lake executable to use; defaults to lake on the path.",
        ),
        ProfileSetting(
            name="LEAN_TOOLCHAIN",
            required=False,
            meaning="Limit checks to one Lean toolchain version.",
        ),
    ),
)

DECLARATION = ConnectorDeclaration.provides_nothing(
    title="Lean",
    profile=PROFILE,
)
