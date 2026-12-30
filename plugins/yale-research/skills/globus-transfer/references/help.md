# Globus Transfer

Globus Transfer, included in Yale Research, copies a defined file set between Globus
collections (connected storage locations) and checks what arrived. Yale Research also
requires Research Core.

Provide the source and destination, selected files or directory, intended layout and whether the
copy is for staging, restoration or an archive. The skill verifies collection access and exact
paths, checks for destination collisions and shows the direct transfer command. Each remote
write needs explicit approval of its exact scope and overwrite behavior; unchanged approvals
can be reused. Transfers use encryption and checksum verification, followed by task-status and
complete destination comparisons. The result reports coverage, faults, skipped files and
uncertainty. A successful task alone does not prove the entire intended file set arrived.
Existing destination files are preserved by default. Authentication and MFA remain your actions;
tokens never belong in chat. This skill never deletes through Globus or decides scientific
suitability, retention or permission to remove a local copy.

Try: "Prepare a transfer of this sample directory to our NAS; show the exact destination before copying."
