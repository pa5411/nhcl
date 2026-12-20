from pathlib import Path
import json
import os
import subprocess
import tempfile 
import pypdf # verify pdf files 
import shutil
from PIL import Image # verify images 

ACTION      = os.environ["ACTION"]
TITLE       = os.environ["TITLE"]
RELEASE_ID  = os.environ["RELEASE_ID"]
RELEASE_TAG = os.environ["RELEASE_TAG"]
BODY        = os.environ["BODY"]
REPO        = os.environ["GITHUB_REPOSITORY"]

images = list()
pdfFiles = list()

with tempfile.TemporaryDirectory() as tmpdirname:
    tempDir = Path(tmpdirname)

    print("Check and download any files")
    args = ["gh", "release", "download", RELEASE_TAG, "--repo", REPO, "--dir", str(tempDir)]
    result = subprocess.run(args, timeout=300, capture_output=True, text=True)

    if result.returncode != 0 and "no assets to download" not in result.stderr:
        raise subprocess.CalledProcessError(result.returncode, args, stderr=result.stderr)

    print("Check and create directory if needed")
    directory = Path(f"content/News/{RELEASE_ID}")
    file = directory / "index.md"
    if directory.is_dir():
        shutil.rmtree(directory) # clears existing assets if they need to be edited
    directory.mkdir(parents=True)

    for asset in tempDir.iterdir():
        if asset.stat().st_size > 10 * 1024 * 1024:
            print(f"File too large: {asset.name}")
            continue

        if not asset.is_file():
            continue
        if asset.suffix.lower() == ".pdf":
            try:
                pypdf.PdfReader(asset, strict=True)
                pdfFiles.append(asset.name)
            except Exception as e:
                print(f"Unable to verify PDF {asset.name}: {e}")
                continue
        else:
            try:
                with Image.open(asset) as img:
                    if img.format not in ("JPEG", "PNG"):
                        raise ValueError("Unsupported image format")
                    img.verify()
                images.append(asset.name)
            except Exception as e:
                print(f"Unable to verify image file {asset.name}: {e}")
                continue
        shutil.copyfile(asset, directory / asset.name)     

content = f"""+++
title = {json.dumps(TITLE)}
+++

{BODY}
"""

if pdfFiles:
    content = content + "\n\n News Details:\n"
    for f in pdfFiles:
        content = content + f"[PDF File]({f})\n"

if images:
    content = content + "{{< gallery >}}" + "\n"
    for f in images:
        content = content + f'<img src="{f}" class="grid-w20" />' + "\n"
    content = content + "{{< /gallery >}}"


print("Creating news post")
with open(file, "w", encoding="utf-8") as f:
  f.write(content)
