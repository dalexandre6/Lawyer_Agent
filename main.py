from pathlib import Path
import runpy
import sys


src_dir = Path(__file__).parent / "src"
sys.path.insert(0, str(src_dir))
runpy.run_path(str(src_dir / "main.py"), run_name="__main__")
