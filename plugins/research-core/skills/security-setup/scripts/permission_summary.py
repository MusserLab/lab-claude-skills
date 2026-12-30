"""Show selected saved permissions. Never edit or run settings.

Use a trusted Python with -I -B -S. Folder names and patterns are visible.
Use --user-default to compare a second agreed file for a Codex name.
Use --command-approvals separately for one Claude settings file or one
Codex rules directory. Only counts and fixed fields leave that check.
The separate --mac-folder option queries one directory for this process only.
These reports cannot prove what other tools or individual file operations can do.
"""

import json
import os
from pathlib import Path
import re
import stat
import sys
import unicodedata


def unique_object(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError
    return result


def invalid_number(_):
    raise ValueError


def linked(meta):
    # Include Windows junctions and other reparse points.
    return (stat.S_ISLNK(meta.st_mode) or
            bool(getattr(meta, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT))


def read_text(path, limit=8 * 1024 * 1024):
    # No searching, following a final symlink, or reading device/pipe contents.
    meta = path.lstat()
    if not stat.S_ISREG(meta.st_mode) or linked(meta):
        raise OSError
    flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0)
    with os.fdopen(os.open(path, flags), "rb") as source:
        if not os.path.samestat(meta, os.fstat(source.fileno())):
            raise OSError
        raw = source.read(limit + 1)
    if len(raw) > limit:
        raise OSError
    return raw.decode("utf-8-sig")


def read_settings(path):
    if path.name == "config.toml":
        import tomllib

        return tomllib.loads(read_text(path))
    obj = json.loads(read_text(path), object_pairs_hook=unique_object, parse_constant=invalid_number)
    if not isinstance(obj, dict):
        raise ValueError
    return obj


def runner(command):
    """Recognize common general-purpose programs, not arbitrary command text."""
    name = re.split(r"[/\\]", command.lower())[-1]
    return bool(re.fullmatch(r"(?:bash|zsh|sh|dash|ksh|fish|cmd|powershell|pwsh|env|"
                             r"python[0-9.]*|node|ruby|perl|rscript|osascript)(?:\.exe)?", name))


def mentions_settings(text):
    return any(name in text.lower() for name in
               ("settings.json", "settings.local.json", "config.toml", ".rules"))


def claude_approvals(data):
    counts = dict(allow=0, ask=0, deny=0, blanket_shell=0, general_runner=0,
                  mentions_settings=0, excluded=0)
    result = {"status": "read", "counts": counts}
    summary = Summary()
    permissions = summary.table(data, "permissions")
    for kind in ("allow", "ask", "deny"):
        items = permissions.get(kind, [])
        if not isinstance(items, list):
            summary.unknown.add(kind)
            continue
        for item in items:
            if not isinstance(item, str):
                summary.unknown.add(kind)
                continue
            if not item.startswith(("Bash", "PowerShell")):
                continue
            match = re.fullmatch(r"(?:Bash|PowerShell)(?:\((.*)\))?", item, re.S)
            if not match:
                summary.unknown.add(kind)
                continue
            counts[kind] += 1
            if kind == "allow":
                command = (match[1] or "").strip()
                counts["blanket_shell"] += command in ("", "*")
                counts["mentions_settings"] += mentions_settings(command)
                if command.endswith((" *", ":*")):
                    words = command[:-2].split()
                    if words and runner(words[0]) and all(w.startswith("-") for w in words[1:]):
                        counts["general_runner"] += 1
    excluded = summary.table(data, "sandbox").get("excludedCommands", [])
    if isinstance(excluded, list) and all(isinstance(s, str) and s for s in excluded):
        counts["excluded"] = len(excluded)
    else:
        summary.unknown.add("excludedCommands")
    summary.scalar(summary.table(data, "autoMode"), result, "classifyAllShell")
    if summary.unknown:
        result["status"] = "partial"
    return result


def codex_prefix(statement):
    """Parse a literal prefix_rule as data, without executing Starlark."""
    import ast

    call = statement.value if isinstance(statement, ast.Expr) else None
    if not (isinstance(call, ast.Call) and isinstance(call.func, ast.Name)
            and call.func.id == "prefix_rule" and not call.args):
        raise ValueError
    fields = unique_object([(k.arg, ast.literal_eval(k.value)) for k in call.keywords])
    if set(fields) - {"pattern", "decision", "justification", "match", "not_match"}:
        raise ValueError
    decision = fields.get("decision", "allow")
    pattern = fields.get("pattern")
    if decision not in ("allow", "prompt", "forbidden") or not isinstance(pattern, list) or not pattern:
        raise ValueError
    tokens = [p if isinstance(p, list) else [p] for p in pattern]
    if not all(slot and all(isinstance(s, str) and s for s in slot) for slot in tokens):
        raise ValueError
    return decision, tokens


def codex_approvals(directory):
    import ast
    import warnings

    counts = dict(allow=0, prompt=0, forbidden=0, general_runner=0, mentions_settings=0)
    result = {"status": "read", "files": 0, "counts": counts}
    # No recursive discovery. Bound untrusted input and suppress parser diagnostics.
    with os.scandir(directory) as entries, warnings.catch_warnings():
        warnings.simplefilter("error")
        for entry in entries:
            if not entry.name.endswith(".rules"):
                continue
            if result["files"] == 64:
                result["status"] = "partial"
                break
            result["files"] += 1
            try:
                if entry.stat(follow_symlinks=False).st_nlink != 1:
                    raise OSError
                tree = ast.parse(read_text(Path(entry.path), 512 * 1024))
            except (OSError, SyntaxError, ValueError, RecursionError, Warning):
                result["status"] = "partial"
                continue
            for statement in tree.body:
                try:
                    decision, tokens = codex_prefix(statement)
                except (ValueError, RecursionError, TypeError):
                    result["status"] = "partial"
                    continue
                counts[decision] += 1
                if decision != "allow":
                    continue
                # Each position can list alternatives. Flag a prefix as broad if
                # it can end at a runner or its options, without a fixed script.
                options_only = all(any(t.startswith("-") for t in slot) for slot in tokens[1:])
                if any(map(runner, tokens[0])) and options_only:
                    counts["general_runner"] += 1
                counts["mentions_settings"] += any(mentions_settings(t) for slot in tokens for t in slot)
    return result


def command_approvals(path):
    if (not path.is_absolute() or ".." in path.parts or path.drive.startswith("\\\\")
            or path.name not in ("settings.json", "settings.local.json", "rules")):
        return {"status": "unsupported"}
    try:
        for component in [*reversed(path.parents), path]:
            meta = component.lstat()
            if linked(meta):
                raise OSError
        if path.name == "rules":
            return codex_approvals(path)
        return claude_approvals(read_settings(path))
    except FileNotFoundError:
        return {"status": "missing"}


def folder(value):
    # Only in typed filesystem fields. Keep combining marks and original spelling.
    # Allow the drive colon, but withhold URLs, assignments and control text.
    if not isinstance(value, str) or not value.strip() or len(value) > 4096:
        return False
    path = value[2:] if re.match(r"^[A-Za-z]:[\\/]", value) else value
    return all(c.isalnum() or c in "_ ./\\~*?+,[]@'’()&%#-" or
               unicodedata.category(c).startswith("M") for c in path)


def codex_root(value):
    # Relative folder names belong inside a scoped table, not at its top level.
    return folder(value) and (value.startswith(("/", "~/", "~\\", "\\\\")) or
                              re.match(r"^[A-Za-z]:[\\/]", value) is not None)


def references_user_default(user_file, name):
    """Compare one missing reference without returning names or merging settings."""
    if user_file is None:
        return False
    try:
        user = read_settings(user_file)
    except (OSError, ValueError, RecursionError):
        return False
    profiles = user.get("permissions")
    return (user.get("default_permissions") == name and isinstance(profiles, dict)
            and isinstance(profiles.get(name), dict))


class Summary:
    def __init__(self):
        self.saved = {}
        self.withheld = {}
        self.unknown = set()

    def table(self, source, key):
        value = source.get(key, {})
        if isinstance(value, dict):
            return value
        self.unknown.add(key)
        return {}

    def scalar(self, source, target, key, choices=None):
        if key not in source:
            return
        value = source[key]
        matches = type(value) is bool if choices is None else value in choices
        if matches:
            target[key] = value
        else:
            self.unknown.add(key)

    def paths(self, source, target, key, valid=folder):
        if key not in source:
            return
        items = source[key]
        if not isinstance(items, list):
            self.unknown.add(key)
            return
        target[key] = [item for item in items if valid(item)]
        if len(target[key]) != len(items):
            self.unknown.add(key)

    def claude(self, data):
        permissions = self.table(data, "permissions")
        rules = {}
        self.scalar(permissions, rules, "defaultMode",
                    ("default", "manual", "auto", "acceptEdits", "plan", "dontAsk", "bypassPermissions"))
        self.scalar(permissions, rules, "blockReadsOutsideWorkingDirectories")
        self.paths(permissions, rules, "additionalDirectories")
        for kind in ("allow", "ask", "deny"):
            if kind not in permissions:
                continue
            items = permissions[kind]
            if not isinstance(items, list):
                self.unknown.add(kind)
                continue
            rules[kind] = []
            for rule in items:
                if not isinstance(rule, str):
                    self.unknown.add(kind)
                elif rule in ("Read", "Edit"):
                    rules[kind].append(rule)
                elif rule.startswith(("Read(", "Edit(")):
                    if rule.endswith(")") and folder(rule[5:-1]):
                        rules[kind].append(rule)
                    else:
                        self.unknown.add(kind)
                else:
                    self.withheld["other_tool_rules"] = self.withheld.get("other_tool_rules", 0) + 1
        if rules:
            self.saved["permissions"] = rules

        sandbox = self.table(data, "sandbox")
        controls = {}
        for key in ("enabled", "allowUnsandboxedCommands", "failIfUnavailable", "autoAllowBashIfSandboxed"):
            self.scalar(sandbox, controls, key)
        excluded = sandbox.get("excludedCommands", [])
        if not isinstance(excluded, list):
            self.unknown.add("excludedCommands")
        elif excluded:
            self.withheld["excluded_commands"] = len(excluded)
        files = self.table(sandbox, "filesystem")
        paths = {}
        for key in ("allowRead", "denyRead", "allowWrite", "denyWrite"):
            self.paths(files, paths, key)
        for key in ("disabled", "allowManagedReadPathsOnly"):
            self.scalar(files, paths, key)
        if paths:
            controls["filesystem"] = paths
        if controls:
            self.saved["sandbox"] = controls

    def codex(self, data, profile, user_file):
        self.scalar(data, self.saved, "approvals_reviewer", ("user", "auto_review"))
        self.scalar(data, self.saved, "sandbox_mode", ("read-only", "workspace-write", "danger-full-access"))
        if isinstance(data.get("approval_policy"), dict):
            policy = data["approval_policy"]
            granular = self.table(policy, "granular")
            flags = {}
            for key in ("sandbox_approval", "rules", "request_permissions", "skill_approval", "mcp_elicitations"):
                self.scalar(granular, flags, key)
            if not flags or len(flags) != len(granular) or len(policy) != 1:
                self.unknown.add("approval_policy")
            self.saved["approval_policy"] = {"granular": flags}
        else:
            self.scalar(data, self.saved, "approval_policy", ("never", "on-request", "on-failure", "untrusted"))
        legacy = self.table(data, "sandbox_workspace_write")
        if legacy:
            settings = {}
            self.paths(legacy, settings, "writable_roots", valid=codex_root)
            for key in ("network_access", "exclude_tmpdir_env_var", "exclude_slash_tmp"):
                self.scalar(legacy, settings, key)
            self.saved["sandbox_workspace_write"] = settings

        builtins = (":workspace", ":read-only", ":danger-full-access")
        selected = data.get("default_permissions")
        if selected is not None:
            if not isinstance(selected, str) or not selected:
                self.unknown.add("default_permissions")
                selected = None
            else:
                # Never echo arbitrary profile identifiers or enumerate unrelated projects.
                self.saved["default_permissions"] = selected if selected in builtins else "custom"
        profiles = self.table(data, "permissions")
        name = profile or selected
        if profile:
            self.saved["profile_requested_separately"] = True
            if selected is not None:
                self.saved["matches_saved_default"] = profile == selected
        if not name:
            if profiles:
                self.unknown.add("profile_definition")
            return
        # Keep inherited rules separate. The client resolves precedence at launch.
        seen = set()
        while name is not None:
            if not isinstance(name, str) or name in seen or (seen and name == ":danger-full-access"):
                self.unknown.add("profile_definition")
                break
            if name in builtins:
                if seen:
                    self.saved.setdefault("parents", []).append({"builtin": name})
                break
            if name not in profiles and references_user_default(user_file, name):
                self.saved["references_user_default"] = True
                break
            if not isinstance(profiles.get(name), dict):
                self.unknown.add("profile_definition")
                break
            definition = profiles[name]
            rules = self.profile_rules(definition)
            if seen:
                self.saved.setdefault("parents", []).append(rules)
            else:
                self.saved.update(rules)
            seen.add(name)
            name = definition.get("extends")

    def profile_rules(self, definition):
        result = {}
        if set(definition) - {"filesystem", "network", "workspace_roots", "description", "extends"}:
            self.unknown.add("profile_options")
        network = self.table(definition, "network")
        if "enabled" in network:
            if type(network["enabled"]) is bool:
                result["network_enabled"] = network["enabled"]
            else:
                self.unknown.add("network_enabled")
        roots = self.table(definition, "workspace_roots")
        if roots:
            result["workspace_roots"] = {p: v for p, v in roots.items() if codex_root(p) and type(v) is bool}
            if len(roots) != len(result["workspace_roots"]):
                self.unknown.add("workspace_roots")
        entries = self.table(definition, "filesystem")
        special = (":root", ":minimal", ":workspace_roots", ":tmpdir", ":slash_tmp")
        levels = ("read", "write", "deny")
        files = {}
        for root, value in entries.items():
            if root not in special and not codex_root(root):
                self.unknown.add("filesystem")
            elif value in levels:
                files[root] = value
            elif isinstance(value, dict):
                files[root] = {p: v for p, v in value.items() if folder(p) and v in levels}
                if len(files[root]) != len(value):
                    self.unknown.add("filesystem")
            else:
                self.unknown.add("filesystem")
        if "filesystem" in definition:
            result["filesystem"] = files
        return result


def mac_folder(path):
    """Ask macOS for this command's directory rights without listing or opening it."""
    if sys.platform != "darwin" or os.access not in os.supports_follow_symlinks:
        return {"status": "unsupported"}
    if path.anchor != "/" or not path.name or ".." in path.parts:
        return {"status": "unsupported"}
    try:
        # Do not resolve a shortcut into a different location or enumerate a parent.
        current = Path("/")
        for part in path.parts[1:]:
            current /= part
            if not stat.S_ISDIR(current.lstat().st_mode):
                return {"status": "unavailable"}
    except PermissionError:
        return {"status": "metadata_denied"}
    except OSError:
        return {"status": "unavailable"}
    return {"status": "command_rights",
            "read": os.access(path, os.R_OK, follow_symlinks=False),
            "write": os.access(path, os.W_OK, follow_symlinks=False),
            "search": os.access(path, os.X_OK, follow_symlinks=False)}


def inspect(args):
    if len(args) == 2 and args[0] == "--command-approvals":
        return command_approvals(Path(args[1]))
    if len(args) == 2 and args[0] == "--mac-folder":
        return mac_folder(Path(args[1]))
    if len(args) not in (1, 3):
        return {"status": "unsupported"}
    path = Path(args[0])
    codex = path.name == "config.toml"
    if not path.is_absolute() or not (codex or path.name in ("settings.json", "settings.local.json")):
        return {"status": "unsupported"}
    profile = user_file = None
    if len(args) == 3:
        if not codex or not args[2]:
            return {"status": "unsupported"}
        if args[1] == "--permission-profile":
            profile = args[2]
        elif args[1] == "--user-default":
            user_file = Path(args[2])
            if not user_file.is_absolute() or user_file.name != "config.toml" or user_file == path:
                return {"status": "unsupported"}
        else:
            return {"status": "unsupported"}
    try:
        data = read_settings(path)
    except FileNotFoundError:
        return {"status": "missing"}
    summary = Summary()
    if data.get("hooks"):
        summary.withheld["hooks"] = True
    if codex:
        summary.codex(data, profile, user_file)
    else:
        summary.claude(data)
    return {"status": "partial" if summary.unknown else "read", "saved": summary.saved,
            "unknown": sorted(summary.unknown), "withheld": summary.withheld}


if __name__ == "__main__":
    # Parser errors can contain the input line. Do not forward diagnostics.
    try:
        report = inspect(sys.argv[1:])
    except ImportError:
        report = {"status": "unsupported"}
    except (ValueError, RecursionError):
        report = {"status": "invalid"}
    except Exception:
        report = {"status": "unavailable"}
    print(json.dumps(report, ensure_ascii=True, allow_nan=False))
    sys.exit(0 if report["status"] in ("read", "partial", "missing", "command_rights") else 2)
