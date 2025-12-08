from pathlib import Path
import sys

# Ensure repository root is importable when tests run in isolated environments
ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
