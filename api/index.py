import sys
from pathlib import Path

# Ensure repository root is on sys.path for Vercel Python serverless runtime
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from genox.server.app import app

__all__ = ["app"]
