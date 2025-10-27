import os
import re

# directory to scan
root_dir = "D:/VIPERTIK/Web Development Projets/PLanetbiz/papr/papr"

# regex pattern to match <Link href="..."><a>...</a></Link>
pattern = re.compile(
    r"<Link([^>]*)>\s*<a([^>]*)>(.*?)</a>\s*</Link>",
    re.DOTALL
)

def fix_links_in_file(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    # replace <Link ...><a ...>text</a></Link> with <Link ...>text</Link>
    new_content = re.sub(
        pattern,
        lambda m: f"<Link{m.group(1)}>{m.group(3)}</Link>",
        content
    )

    if content != new_content:
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(new_content)
        print(f"✅ Fixed: {filepath}")

def scan_directory(directory):
    for root, _, files in os.walk(directory):
        for file in files:
            if file.endswith((".js", ".jsx", ".tsx", ".ts")):
                fix_links_in_file(os.path.join(root, file))

if __name__ == "__main__":
    scan_directory(root_dir)
    print("\n🎯 All done! Review changes with git diff or VSCode search.")
