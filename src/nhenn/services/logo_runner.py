import subprocess
import shutil
from pathlib import Path

import nhenn.utils.logging as logging


LOGO_PATH = Path(__file__).parent / "bin" / "nhenn-logo"  # relative path to the logo binary

def run_logo(logger: logging.Logger) -> None:
    """
    Run external logo binary if available.
    Ignore errors (non-blocking).
    """
    try:
        subprocess.run([LOGO_PATH], check=False)
    except Exception:
        logger.error("Failed to run logo binary. Make sure it is built and available at the expected path.")
