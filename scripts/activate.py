#!/usr/bin/env python3
"""Activate the UI design skill set for one project through axt."""
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

SKILLS = {  # name -> `git clone` arguments for the vault when missing
    "ui-ux-pro-max": "https://github.com/nextlevelbuilder/ui-ux-pro-max-skill.git",
    "taste-skill": "https://github.com/Leonxlnx/taste-skill.git",
    "unslop": "https://github.com/heydamir/unslop.git",
    "21st": "https://github.com/21st-dev/claude-code-plugin.git 21st-claude-code-plugin",
    "hallmark": "https://github.com/Nutlope/hallmark.git",
    "astryx": "https://github.com/meta/astryx.git astryx-repo",
    "hairline-create": "https://github.com/lucasmarkes/hairline.git",
    "hairline-adopt": "https://github.com/lucasmarkes/hairline.git",
}
# Skills too deep in their repository for axt to find; they need a link at the vault root.
DEEP = {
    "21st": "21st-claude-code-plugin/plugins/21st/skills/21st",
    "astryx": "astryx-repo/plugins/astryx/skills/astryx",
}
PLUGINS = {  # id -> marketplace repository
    "emil@emilkowalski": "emilkowalski/skills",
    "impeccable@impeccable": "pbakaus/impeccable",
}
MCP_21ST = "https://21st.dev/api/mcp"
STAGES = ("1. 기획            ui-ux-pro-max, 21st (참고 화면·컴포넌트 검색)\n"
          "2. 초기 구현       taste-skill / hallmark / astryx 중 하나\n"
          "3. 디테일 및 모션  emil:emil-design-eng, hairline-create / hairline-adopt (선화)\n"
          "4. 검수 및 보정    impeccable:impeccable / unslop")


def run(*cmd, cwd=None):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)


def fail(msg):
    sys.exit(f"✗ {msg}")


def load(path):
    """JSON object at `path`, {} when absent. Broken files stop the run."""
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except ValueError as e:
        fail(f"JSON 형식 오류: {path} ({e})")
    if not isinstance(data, dict):
        fail(f"JSON 객체가 아님: {path}")
    return data


def locate(start):
    """(main checkout, current worktree or None)"""
    top = run("git", "rev-parse", "--show-toplevel", cwd=start)
    if top.returncode:
        return start, None
    here = Path(top.stdout.strip()).resolve()
    first = run("git", "worktree", "list", "--porcelain", cwd=here).stdout.splitlines()
    main = Path(first[0].removeprefix("worktree ")).resolve()
    if "bare" in first[1:2]:
        return here, None
    return main, (here if here != main else None)


def plugin_state(root, pid):
    """Effective project value (settings.local.json wins) and its file."""
    for name in ("settings.local.json", "settings.json"):
        enabled = load(root / ".claude" / name).get("enabledPlugins")
        if isinstance(enabled, dict) and pid in enabled:
            return enabled[pid] is True, name
    return False, None


def ignored(root, rel):
    return run("git", "check-ignore", "-q", rel, cwd=root).returncode == 0


def mcp_registered(root):
    """Is the 21st MCP server registered for this project (local, project or user scope)?"""
    conf = load(Path.home() / ".claude.json")
    scopes = [conf, conf.get("projects", {}).get(str(root), {}), load(root / ".mcp.json")]
    return any("21st" in (s.get("mcpServers") or {}) for s in scopes)


def register_mcp(root):
    r = run("claude", "mcp", "add", "--transport", "http", "--scope", "local", "21st", MCP_21ST, cwd=root)
    if r.returncode:
        fail(f"21st MCP 등록 실패: {(r.stderr or r.stdout).strip()}")


def tool_warnings():
    """Things the linked skills call that activation itself does not install."""
    if shutil.which("astryx"):
        return []
    return ["astryx CLI 없음. astryx 스킬을 쓰려면: npm i -g @astryxdesign/cli"]


def preflight():
    for tool in ("axt", "claude"):
        if not shutil.which(tool):
            fail(f"{tool} 명령을 찾을 수 없음")
    vault = Path.home() / ".axt/vault/skills"
    listed = {l.split()[0] for l in run("axt", "vault", "list").stdout.splitlines()
              if len(l.split()) > 1 and l.split()[1] == "skill"}
    installed = load(Path.home() / ".claude/plugins/installed_plugins.json").get("plugins", {})
    missing = {}  # one clone can provide several skills
    for name, source in SKILLS.items():
        if name not in listed:
            missing.setdefault(source, []).append(name)
    problems = []
    for source, names in missing.items():
        steps = [f"git -C {vault} clone {source}"]
        deep = [n for n in names if n in DEEP]
        if deep and (vault / DEEP[deep[0]]).is_dir():
            steps = []  # already cloned, only the link is missing
        steps += [f"ln -s {vault / DEEP[n]} {vault / n}" for n in deep]
        problems.append(f"볼트에 없음: {', '.join(names)}\n    " + " && ".join(steps))
    problems += [f"플러그인 미설치: {p}\n    claude plugin marketplace add {repo} && claude plugin install {p}"
                 f" && claude plugin disable --scope user {p}"
                 for p, repo in PLUGINS.items() if p not in installed]
    if problems:
        fail("사전 점검 실패 (변경한 내용 없음)\n  " + "\n  ".join(problems))


def axt(root, *args):
    r = run("axt", *args, cwd=root)
    if r.returncode:
        fail(f"axt {' '.join(args)}: {(r.stderr or r.stdout).strip()}")


def enable_plugins(root):
    for pid in PLUGINS:
        if not plugin_state(root, pid)[0]:
            axt(root, "plugin", "enable", "--scope", "project", pid)


def report(main, worktree):
    ok = True
    print(f"프로젝트: {main}")
    for name in SKILLS:
        path = main / ".claude/skills" / name
        good = (path / "SKILL.md").is_file()
        ok &= good
        print(f"  {'✓' if good else '✗'} 스킬     {name}")
    good = mcp_registered(main)
    ok &= good
    print(f"  {'✓' if good else '✗'} MCP      21st")
    for root in filter(None, (main, worktree)):
        if root == worktree:
            print(f"워크트리: {worktree}")
        for pid in PLUGINS:
            good, source = plugin_state(root, pid)
            if root == main:
                ok &= good
            note = f" ({source}에서 비활성화됨)" if source and not good else ""
            print(f"  {'✓' if good else '✗'} 플러그인 {pid}{note}")
    return ok


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("project", nargs="?", default=".")
    ap.add_argument("--check", action="store_true", help="report only, change nothing")
    args = ap.parse_args()

    start = Path(args.project).expanduser().resolve()
    if not start.is_dir():
        fail(f"폴더가 없음: {start}")
    root, worktree = locate(start)
    # In the home folder, project scope is ~/.claude, i.e. the global settings.
    if root == Path.home().resolve():
        fail("홈 폴더에는 적용할 수 없음 (전역 설정과 같은 위치)")

    if args.check:
        ok = report(root, worktree)
        for w in tool_warnings():
            print(f"! {w}")
        sys.exit(0 if ok else 1)

    preflight()
    for base in filter(None, (root, worktree)):  # reject broken JSON before any write
        for name in ("settings.json", "settings.local.json"):
            load(base / ".claude" / name)
    extensions = load(root / ".axt-profile.json").get("extensions")
    recorded = extensions.get("skills", []) if isinstance(extensions, dict) else []

    backup = root / ".axt-profile.json.bak"
    had_backup = backup.exists()
    warnings = []
    for name in SKILLS:
        path = root / ".claude/skills" / name
        if path.exists() and not path.is_symlink():
            warnings.append(f"{name}: 프로젝트에 실제 폴더가 있어 그대로 둠")
        elif name not in recorded or not (path / "SKILL.md").is_file():
            axt(root, "project", "add", "skill", name)
    if not had_backup:  # axt leaves one behind; keep only a backup that predates this run
        backup.unlink(missing_ok=True)
    enable_plugins(root)
    if not mcp_registered(root):
        register_mcp(root)
        warnings.append("21st MCP를 이 프로젝트에 등록함. 로그인한 적이 없으면 세션에서 /mcp → 21st → Authenticate")
    if worktree:
        if ignored(worktree, ".claude/settings.json"):
            enable_plugins(worktree)
        else:
            warnings.append("워크트리의 .claude/가 git에서 제외되지 않아 플러그인을 켜지 않음. "
                            "메인 체크아웃에서 세션을 시작해야 함")
    if run("git", "rev-parse", "--git-dir", cwd=root).returncode == 0:
        exposed = [p for p in (".claude/settings.json", ".claude/skills/unslop", ".axt-profile.json")
                   if not ignored(root, p)]
        if exposed:
            warnings.append("git에서 제외되지 않은 파일 (링크는 이 장비의 절대 경로이므로 커밋 주의): "
                            + ", ".join(exposed))

    warnings += tool_warnings()

    ok = report(root, worktree)
    for w in warnings:
        print(f"! {w}")
    if not ok:
        fail("일부 항목이 활성화되지 않음")
    print(f"\n{STAGES}\n\nClaude Code 세션을 다시 시작하면 적용됨")


if __name__ == "__main__":
    main()
