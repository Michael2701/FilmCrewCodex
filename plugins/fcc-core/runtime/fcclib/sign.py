"""Owner signatures (ADR-0004).

Owner records are signed with OpenSSH signatures (`ssh-keygen -Y sign/verify`). The owner's private key is
passphrase-protected and never loaded into an ssh-agent, so a process that cannot type the passphrase cannot sign.
The verifier needs only the public trust anchor (an OpenSSH `allowed_signers` file).

The trust anchor is the root of authority, so it must not be writable by the account the agent runs as. In `strict`
policy the gate refuses an anchor (or any parent directory) that the current user can modify. `user` policy exists for
isolated fixtures only and is reported in every gate decision.
"""

from __future__ import annotations

import os
import shutil
import stat
import subprocess
from dataclasses import dataclass
from pathlib import Path

NAMESPACES = {
    "approval": "filmcrewcodex-approval",
    "delegation": "filmcrewcodex-delegation",
    "revocation": "filmcrewcodex-revocation",
    "consent": "filmcrewcodex-consent",
}

STRICT_ANCHOR = Path("/etc/filmcrewcodex/allowed_signers")


class SignatureError(Exception):
    pass


@dataclass
class AnchorStatus:
    path: Path
    policy: str  # strict | user
    ok: bool
    reason: str


def _ssh_keygen() -> str:
    exe = shutil.which("ssh-keygen")
    if not exe:
        raise SignatureError("ssh-keygen not found; OpenSSH >= 8.2 is required for owner signatures")
    return exe


def _user_can_modify(p: Path) -> bool:
    st = p.stat()
    uid = os.getuid()
    if st.st_uid == uid:
        return True
    if st.st_mode & stat.S_IWOTH:
        return True
    if st.st_mode & stat.S_IWGRP and st.st_gid in os.getgroups():
        return True
    return False


def check_anchor(path: Path, policy: str) -> AnchorStatus:
    """Fail-closed check of the trust anchor."""
    if policy not in ("strict", "user"):
        return AnchorStatus(path, policy, False, f"unknown anchor policy {policy!r}")
    if not path.is_file():
        return AnchorStatus(path, policy, False, f"trust anchor {path} not found")
    if path.is_symlink():
        return AnchorStatus(path, policy, False, f"trust anchor {path} is a symlink")
    if policy == "user":
        return AnchorStatus(path, policy, True, "user-writable anchor accepted (fixture policy; not tamper-proof)")
    if os.getuid() == 0:
        return AnchorStatus(path, policy, False, "strict policy cannot be verified when running as root")
    chain = [path] + list(path.resolve().parents)
    for p in chain:
        try:
            if _user_can_modify(p):
                return AnchorStatus(path, policy, False,
                                    f"{p} is modifiable by the current user; strict policy requires a root-owned, "
                                    "non-writable trust anchor (see docs/INSTALL.md 'Owner key setup')")
        except FileNotFoundError:
            return AnchorStatus(path, policy, False, f"{p} missing")
    return AnchorStatus(path, policy, True, "strict anchor")


def sign_file(path: Path, private_key: Path, kind: str) -> Path:
    """Create `<path>.sig`. Called by the human-run `fcc owner sign` (interactive passphrase) and by tests."""
    ns = NAMESPACES[kind]
    env = dict(os.environ)
    env.pop("SSH_AUTH_SOCK", None)  # never sign through an ssh-agent (ADR-0004)
    sig = Path(str(path) + ".sig")
    if sig.exists():
        sig.unlink()
    r = subprocess.run([_ssh_keygen(), "-Y", "sign", "-f", str(private_key), "-n", ns, str(path)],
                       env=env, capture_output=True, text=True)
    if r.returncode != 0 or not sig.exists():
        raise SignatureError(f"signing failed: {r.stderr.strip()}")
    return sig


def verify_file(path: Path, principal: str, kind: str, anchor: Path, data: bytes | None = None) -> tuple[bool, str]:
    """Verify `<path>.sig` for `principal` under the record-type namespace. Pass `data` (the bytes the caller parsed)
    so the verified bytes and the parsed bytes are the same (no read/verify race, audit A-18)."""
    sig = Path(str(path) + ".sig")
    if not sig.is_file():
        return False, f"no signature file {sig.name}"
    ns = NAMESPACES.get(kind)
    if ns is None:
        return False, f"unknown record kind {kind!r}"
    if not principal or any(c in principal for c in " \t\n,*?!"):
        return False, f"invalid principal {principal!r}"
    payload = data if data is not None else path.read_bytes()
    r = subprocess.run([_ssh_keygen(), "-Y", "verify", "-f", str(anchor), "-I", principal, "-n", ns,
                        "-s", str(sig)], input=payload, capture_output=True)
    r.stderr = r.stderr.decode("utf-8", "replace")  # type: ignore[assignment]
    r.stdout = r.stdout.decode("utf-8", "replace")  # type: ignore[assignment]
    if r.returncode == 0:
        return True, "signature valid"
    return False, (r.stderr or r.stdout).strip().splitlines()[-1] if (r.stderr or r.stdout).strip() else "invalid signature"


def key_is_encrypted(private_key: Path) -> bool:
    """True if the private key cannot be loaded with an empty passphrase."""
    r = subprocess.run([_ssh_keygen(), "-y", "-P", "", "-f", str(private_key)], capture_output=True, text=True)
    return r.returncode != 0
