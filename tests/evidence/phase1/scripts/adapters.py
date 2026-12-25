"""Throwaway native adapters for S1 and S2. Runs as root inside a disposable VM."""
import os, re, subprocess, tempfile
from pathlib import Path

ENV = {**os.environ, "LC_ALL": "C", "DEBIAN_FRONTEND": "noninteractive", "COLUMNS": "400"}


class Refused(Exception):
    """The native tool will not perform this request."""


def run(*argv, ok=(0,)):
    r = subprocess.run(argv, env=ENV, text=True, capture_output=True, stdin=subprocess.DEVNULL)
    if r.returncode not in ok:
        raise Refused(f"{' '.join(argv[:4])}: rc={r.returncode}: {(r.stderr or r.stdout).strip()[-600:]}")
    return r.stdout


def plan(before, after):
    return {"add": sorted(after.keys() - before.keys()), "remove": sorted(before.keys() - after.keys()),
            "change": sorted(k for k in before.keys() & after.keys() if before[k] != after[k])}


class Apt:
    def refresh(self):
        run("apt-get", "update", "-q")

    def inventory(self):
        out = run("dpkg-query", "-W", "-f", "${db:Status-Abbrev}\t${Package}:${Architecture}\t${Version}\n")
        return {n.removesuffix(":amd64").removesuffix(":all"): v for s, n, v in (l.split("\t") for l in out.splitlines()) if s[1] in "iWt"}

    def _argv(self, op, names):
        return ["apt-get", "-y", "-q", {"install": "install", "remove": "remove"}[op], "--", *names]

    def preview(self, op, names):
        after = self.inventory()
        before = dict(after)
        for l in run("apt-get", "-s", *self._argv(op, names)[1:]).splitlines():
            if m := re.match(r"Inst (\S+) (?:\[\S+\] )?\((\S+)", l):
                after[m[1].removesuffix(":amd64")] = m[2]
            elif m := re.match(r"(?:Remv|Purg) (\S+)", l):
                after.pop(m[1].removesuffix(":amd64"), None)
        return plan(before, after)

    def apply(self, op, names):
        run(*self._argv(op, names))


class Dnf:
    def refresh(self):
        run("dnf5", "makecache", "-q")

    def inventory(self):
        out = run("rpm", "-qa", "--qf", "%{NAME}.%{ARCH}\t%{EVR}\n")
        inv = {}
        for l in out.splitlines():
            n, v = l.split("\t")
            if n.startswith("gpg-pubkey"):
                continue  # keys imported by dnf -y are a side effect, reported separately
            inv[f"{n}={v}" if n.startswith("kernel") else n] = v
        return inv

    def _argv(self, op, names):
        return ["dnf5", "-y", op, *(["--allowerasing"] if op == "install" else []), *names]

    def preview(self, op, names):
        import libdnf5
        base = libdnf5.base.Base()
        base.load_config()
        base.setup()
        sack = base.get_repo_sack()
        sack.create_repos_from_system_configuration()
        sack.load_repos()
        goal = libdnf5.base.Goal(base)
        goal.set_allow_erasing(True)  # the CLI also removes dependents on "remove"
        for n in names:
            (goal.add_install if op == "install" else goal.add_remove)(n)
        t = goal.resolve()
        if t.get_problems():
            raise Refused("; ".join(t.get_resolve_logs_as_strings())[-600:])
        before = self.inventory()
        after = dict(before)
        T = libdnf5.transaction
        for p in t.get_transaction_packages():
            q, a = p.get_package(), p.get_action()
            n = f"{q.get_name()}.{q.get_arch()}"
            if q.get_name().startswith("kernel"):
                n += f"={q.get_evr()}"
            if T.transaction_item_action_is_inbound(a):
                after[n] = q.get_evr()
            elif a == T.TransactionItemAction_REMOVE or (a == T.TransactionItemAction_REPLACED and after.get(n) == q.get_evr()):
                after.pop(n, None)
        # a replaced package that also has an inbound version stays, whatever the item order
        for p in t.get_transaction_packages():
            q = p.get_package()
            if T.transaction_item_action_is_inbound(p.get_action()) and not q.get_name().startswith("kernel"):
                after[f"{q.get_name()}.{q.get_arch()}"] = q.get_evr()
        return plan(before, after)

    def apply(self, op, names):
        run(*self._argv(op, names))


class Pacman:
    """Preview uses a synced copy of the databases; conflicts are checked here because --print hides them."""

    def refresh(self):
        pass

    def inventory(self):
        return dict(l.split() for l in run("pacman", "-Q").splitlines())

    @staticmethod
    def _fields(text):
        out, cur, key = [], {}, None
        for l in text.splitlines():
            if m := re.match(r"^(\S[^:]*?)\s*: (.*)$", l):
                key = m[1]
                if key in ("Repository",) or (key == "Name" and "Name" in cur):
                    out.append(cur)
                    cur = {}
                cur[key] = m[2]
            elif key and l.startswith(" "):
                cur[key] += " " + l.strip()
        return [p for p in out + [cur] if "Name" in p]

    @staticmethod
    def _list(p, k):
        v = p.get(k, "None").split()
        return [] if v == ["None"] else v

    @staticmethod
    def _match(spec, name, version, provides):
        m = re.match(r"([^<>=]+)(?:([<>=]+)(.+))?$", spec)
        want, op, ver = m[1], m[2], m[3]
        have = [version] if want == name else []
        have += [p.partition("=")[2] or None for p in provides if p.partition("=")[0] == want]
        for h in have:
            if not op:
                return True
            if h is None:
                continue
            c = int(run("vercmp", h, ver))
            if (c == 0 and "=" in op) or (c < 0 and "<" in op) or (c > 0 and ">" in op):
                return True
        return False

    def preview(self, op, names, conflicts=True):
        before = self.inventory()
        after = dict(before)
        if op == "remove":
            for l in run("pacman", "-Rs", "--print", "--print-format", "%n", "--", *names).splitlines():
                after.pop(l.strip(), None)
            return plan(before, after)
        with tempfile.TemporaryDirectory() as db:
            os.chmod(db, 0o755)
            Path(db, "local").symlink_to("/var/lib/pacman/local")
            run("pacman", "-Sy", "--dbpath", db, "--logfile", "/dev/null")
            out = run("pacman", "-Su", "--needed", "--dbpath", db, "--print", "--print-format", "%n %v %r", "--", *names)
            new = {}
            for l in out.splitlines():
                f = l.split()
                if len(f) == 3 and not l.startswith("::"):
                    new[f[0]] = (f[1], f[2])
            after.update({n: v for n, (v, _) in new.items()})
            if conflicts and new:
                si = self._fields(run("pacman", "-Si", "--dbpath", db, "--", *[f"{r}/{n}" for n, (_, r) in new.items()]))
                qi = [p for p in self._fields(run("pacman", "-Qi")) if p["Name"] not in new]
                for p in si:
                    for q in qi:
                        hit = any(self._match(c, q["Name"], q["Version"], self._list(q, "Provides"))
                                  for c in self._list(p, "Conflicts With") + self._list(p, "Replaces"))
                        hit = hit or any(self._match(c, p["Name"], p["Version"], self._list(p, "Provides"))
                                         for c in self._list(q, "Conflicts With"))
                        if hit:
                            after.pop(q["Name"], None)
        return plan(before, after)

    def apply(self, op, names):
        if op == "remove":
            run("pacman", "-Rs", "--noconfirm", "--", *names)
        else:  # --ask 4 accepts conflict removals, which the preview must have shown
            run("pacman", "-Syu", "--needed", "--noconfirm", "--ask", "4", "--", *names)


def native():
    i = Path("/etc/os-release").read_text()
    return Apt() if "ID=debian" in i else Dnf() if "ID=fedora" in i else Pacman()
