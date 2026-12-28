#!/usr/bin/env python3
"""Forwards to check_metadata.py of the youtube-thumbnail plugin (skill youtube-seo), so the two plugins share one copy."""
import json, pathlib, runpy, sys
p = pathlib.Path('~/.claude/plugins/installed_plugins.json').expanduser()
d = json.loads(p.read_text(encoding='utf-8')).get('plugins', {}) if p.exists() else {}
t = [q for k, v in d.items() if k.startswith('youtube-thumbnail@') for e in v if (q := pathlib.Path(e.get('installPath', '')) / 'skills/youtube-seo/scripts/check_metadata.py').is_file()]
if not t: sys.exit('needs the youtube-thumbnail plugin 2.0.0 or later: claude plugin update youtube-thumbnail@thumbskill')
sys.argv[0] = str(t[0]); runpy.run_path(str(t[0]), run_name='__main__')
