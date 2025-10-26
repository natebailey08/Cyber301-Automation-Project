import shutil
from pathlib import Path
h = Path.home()
shutil.copytree(h / 'spam', h / 'spam_backup')
