"""Compatibility entry point; the protected initial draft is never refrozen."""
from pathlib import Path
import runpy
import sys
if '--freeze-initial' in sys.argv:
    raise SystemExit('既存の固定初稿は変更しません。移行後の検査はverify_migration.pyを使用します。')
runpy.run_path(str(Path(__file__).with_name('verify_migration.py')), run_name='__main__')
