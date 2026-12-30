# File Safety

File Safety, included in Research Core, guides changes to existing files without losing important work.

Provide the exact paths, where the files came from, who uses them and the proposed operation. The
skill protects external inputs, other people's outputs, and shared, reviewed or manually edited
files, including existing analysis outputs still used downstream. Configuration changes must be
explicitly requested. Source-code and document edits may proceed within the requested scope.
Replacing test outputs also requires confirmed ownership and a specifically disposable destination.
In analysis projects, scripts never write to `data/` and write
only to their own output folders. If a file's origin or safe replacement is uncertain, ask before
changing it. These are workflow rules, not mechanical file-access restrictions.

Try: "Check whether rerunning this script would replace existing analysis outputs we still need."
