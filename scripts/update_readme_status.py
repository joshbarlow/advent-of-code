from pathlib import Path
import re
import sys

START_MARKER = "<!-- AOC-STATUS:START -->"
END_MARKER = "<!-- AOC-STATUS:END -->"

ICON_DONE = "🟢"
ICON_FAIL = "🔴"
ICON_TODO = "⚪"


def build_progress_block(pytest_log: str, repo_root: Path) -> str:
    failed_days: set[str] = set()
    passed_days: set[str] = set()
    year_dir = repo_root / "2026"

    for line in pytest_log.splitlines():
        # Matches paths like: FAILED day01/test_solutions.py::test_part_one
        # or: FAILED 2026/day01/test_solutions.py::test_part_one
        m_fail = re.match(r"^(?:2026/)?(day\d+)/\S+\s+FAILED\b", line)
        if m_fail:
            failed_days.add(m_fail.group(1))

        m_pass = re.match(r"^(?:2026/)?(day\d+)/\S+\s+PASSED\b", line)
        if m_pass:
            passed_days.add(m_pass.group(1))

    icons: list[str] = []
    done_count = 0
    fail_count = 0

    for day_num in range(1, 26):
        day_dir = f"day{day_num:02d}"
        test_file = year_dir / day_dir / f"test_{day_dir}.py"

        if day_dir in failed_days:
            icons.append(ICON_FAIL)
            fail_count += 1
        elif test_file.exists() and day_dir in passed_days:
            icons.append(ICON_DONE)
            done_count += 1
        else:
            icons.append(ICON_TODO)

    line_of_stars = " ".join(icons)
    summary = (
        f"**2026:** {line_of_stars}  \n"
        f"{ICON_DONE} Done: {done_count}/25 · "
        f"{ICON_FAIL} Failing: {fail_count} · "
        f"{ICON_TODO} Not started: {25 - done_count - fail_count}"
    )
    return summary


def main() -> None:
    if len(sys.argv) != 3:
        raise SystemExit(
            "Usage: python scripts/update_readme_status.py <pytest_log> <readme_path>"
        )

    log_path = Path(sys.argv[1])
    readme_path = Path(sys.argv[2])
    repo_root = Path(".")

    pytest_log = log_path.read_text(encoding="utf-8")
    block_body = build_progress_block(pytest_log, repo_root)
    new_block = f"{START_MARKER}\n{block_body}\n{END_MARKER}"

    print("=== PYTEST OUTPUT START ===")
    print(pytest_log)
    print("=== PYTEST OUTPUT END ===")

    readme_text = readme_path.read_text(encoding="utf-8")
    pattern = re.compile(
        rf"{re.escape(START_MARKER)}.*?{re.escape(END_MARKER)}",
        re.DOTALL,
    )

    if not pattern.search(readme_text):
        raise RuntimeError(
            f"Markers {START_MARKER} and {END_MARKER} not found in {readme_path}"
        )

    updated = pattern.sub(new_block, readme_text, count=1)
    readme_path.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    main()