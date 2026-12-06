from pathlib import Path
import re

TARGET_DIR = Path(".")
CHARSET_PATTERN = re.compile(r"charset\s*=\s*['\"]?windows-1251['\"]?", re.IGNORECASE)


def convert_shtml_files(root_dir: Path) -> None:
    for path in root_dir.rglob("*.shtml"):
        if not path.is_file():
            continue

        content = path.read_text(encoding="windows-1251")
        updated_content, count = CHARSET_PATTERN.subn("charset=UTF-8", content)

        if count > 0 or content != updated_content:
            path.write_text(updated_content, encoding="utf-8", newline="")
        else:
            path.write_text(content, encoding="utf-8", newline="")

        print(f"Converted: {path} (charset replacements: {count})")


if __name__ == "__main__":
    convert_shtml_files(TARGET_DIR)