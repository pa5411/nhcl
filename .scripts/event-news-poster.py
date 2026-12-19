import sys
from pathlib import Path
import json

ACTION       = sys.argv[1]
TITLE        = sys.argv[2]
ISSUE_NUMBER = sys.argv[3]
BODY         = sys.argv[4]

if ACTION == "opened":
    Path(rf"content/News/{ISSUE_NUMBER}").mkdir(parents=False, exist_ok=False)
    Path(rf"content/News/{ISSUE_NUMBER}/index.md").touch(exist_ok=False)

file = rf"content/News/{ISSUE_NUMBER}/index.md"

content = f"""+++
title = {json.dumps(TITLE)}
+++

{BODY}
"""

with open(file, "w", encoding="utf-8") as f:
  f.write(content)
