"""Streamlit Community Cloud. Один каталог на сеанс."""
from pathlib import Path
import runpy

runpy.run_path(str(Path(__file__).parent / "frontend" / "app.py"),
               init_globals={"cloud": True}, run_name="__main__")
