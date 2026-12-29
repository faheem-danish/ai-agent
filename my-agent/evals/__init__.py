import sys
from pathlib import Path

from dotenv import load_dotenv

# The evals test the agent's own prompt and model, which live in server/.
PROJECT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT / "server"))
load_dotenv(PROJECT / ".env")
