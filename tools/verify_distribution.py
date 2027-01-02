"""Rebuild and test the committed source distribution without downloading anything.

Run from a checked-out repository containing the exact commit under test.
An unavailable installed build backend is a failure, never a skipped/pass check.
The verifier uses only the preinstalled pip/setuptools/wheel and standard library.
"""
import json
import os
from pathlib import Path, PurePosixPath
import subprocess
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SAMPLES = {
    "start": 3, "refine": 3, "mandatory": 3, "keep": 3,
    "clarify": 2, "complex-review": 3, "zh-tw-review": 3,
}

def run(cmd, *, cwd, env, expected=0, report=False):
    r = subprocess.run([str(x) for x in cmd], cwd=cwd, env=env, capture_output=True)
    if r.returncode != expected:
        raise RuntimeError(
            f"Expected exit {expected}, got {r.returncode}: {cmd}\n"
            f"{r.stdout.decode('utf-8', 'replace')}\n{r.stderr.decode('utf-8', 'replace')}"
        )
    if report:
        print(r.stdout.decode("utf-8", "replace"), end="", flush=True)
        print(r.stderr.decode("utf-8", "replace"), end="", flush=True)
    return r.stdout

def main():
    env = os.environ.copy()
    for key in ("PYTHONPATH", "PYTHONHOME", "PYTHONSTARTUP", "PIP_INDEX_URL", "PIP_EXTRA_INDEX_URL", "PIP_FIND_LINKS"):
        env.pop(key, None)
    env.update(PIP_NO_INDEX="1", PIP_DISABLE_PIP_VERSION_CHECK="1",
               PIP_CONFIG_FILE=os.devnull, PYTHONDONTWRITEBYTECODE="1",
               PYTHONNOUSERSITE="1", PYTHONIOENCODING="utf-8")
    py = sys.executable
    commit = run(["git", "-C", ROOT, "rev-parse", "HEAD"], cwd=ROOT, env=env).decode().strip()
    with tempfile.TemporaryDirectory(prefix="qa-dist-") as directory:
        work = Path(directory)
        archive = work / "source.zip"
        run(["git", "-C", ROOT, "archive", "--format=zip", "-o", archive, commit], cwd=ROOT, env=env)
        source = work / "source"
        with zipfile.ZipFile(archive) as z:
            for entry in z.infolist():
                path = PurePosixPath(entry.filename)
                if path.is_absolute() or ".." in path.parts or "\\" in entry.filename:
                    raise RuntimeError("Unsafe archive path")
            z.extractall(source)
        # Verify the complete source ZIP from its own checkout, not a dirty tree.
        run([py,"-B","-m","unittest","discover","-s","tests","-q"],cwd=source,env=env,report=True)
        print("Exact source ZIP regression PASS", commit, flush=True)
        # Do not install or silently skip absent build prerequisites.
        backend = run([py,"-c","import importlib.metadata as m; print(' '.join(n+'='+m.version(n) for n in ('pip','setuptools','wheel')))"],cwd=work,env=env)
        print("Preinstalled build tools:",backend.decode().strip(),flush=True)
        dist=work/"dist"
        print(run([py,"-m","pip","wheel","--no-index","--no-build-isolation","--no-deps","--wheel-dir",dist,source],cwd=work,env=env).decode('utf-8','replace'),end="")
        wheels=list(dist.glob("*.whl"))
        if len(wheels)!=1 or not wheels[0].name.endswith("-py3-none-any.whl"):
            raise RuntimeError("Expected exactly one portable wheel")
        venv=work/"venv"
        run([py,"-m","venv",venv],cwd=work,env=env)
        scripts=venv/("Scripts" if os.name=="nt" else "bin")
        vpy=scripts/("python.exe" if os.name=="nt" else "python")
        cli=scripts/("qa-synth-pro.exe" if os.name=="nt" else "qa-synth-pro")
        print(run([vpy,"-m","pip","install","--no-index","--no-deps",wheels[0]],cwd=work,env=env).decode('utf-8','replace'),end="")
        origin=Path(run([vpy,"-I","-c","import qa_synth_pro; print(qa_synth_pro.__file__)"],cwd=work,env=env).decode().strip()).resolve()
        if not origin.is_relative_to(venv.resolve()):
            raise RuntimeError("Import did not resolve to clean installed environment")
        for name,code in SAMPLES.items():
            f=source/"examples"/(name+".json")
            row=json.loads(f.read_text(encoding="utf-8"))
            original=work/"original.json"
            original.write_text(json.dumps({k:row[k] for k in ("source","target","context")}),encoding="utf-8")
            args=[f,"--input",original]
            if "recommendation" in row:
                args.append("--require-recommendation")
            outputs=[run([py,"-B",source/"check.py",*args],cwd=work,env=env,expected=code),
                     run([vpy,"-I","-m","qa_synth_pro",*args],cwd=work,env=env,expected=code),
                     run([cli,*args],cwd=work,env=env,expected=code)]
            if len(set(outputs))!=1:
                raise RuntimeError(f"Entry-point output mismatch: {name}")
            result=json.loads(outputs[0])
            if result["record"]!="VALID" or result["meaning"]!="UNVERIFIED" or result["acceptance"]!="PENDING" or result["auto_approve"] is not False or result["input"]!="MATCH":
                raise RuntimeError(f"Review contract changed: {name}")
            if "recommendation" in row:
                human=[run([py,"-B",source/"check.py",*args,"--human-report"],cwd=work,env=env,expected=code),
                       run([cli,*args,"--human-report"],cwd=work,env=env,expected=code)]
                if human[0]!=human[1] or "Meaning: UNVERIFIED" not in human[0].decode("utf-8"):
                    raise RuntimeError(f"Human report mismatch: {name}")
            print(f"Distribution parity PASS: {name}",flush=True)
        print(f"Clean wheel install and {len(SAMPLES)} sample parity PASS: {commit}",flush=True)

if __name__=="__main__":
    main()
