"""Builds claude-page.html, the copy of dashboard.html that is published to claude.ai.
claude.ai wraps the page in its own document shell, so this strips ours."""
import re, pathlib
here = pathlib.Path(__file__).parent
src = (here / "dashboard.html").read_text(encoding="utf8")
title = re.search(r"<title>.*?</title>", src, re.S).group(0)
style = re.search(r"<style>.*?</style>", src, re.S).group(0)
body = re.search(r"<body>(.*)</body>", src, re.S).group(1).strip()
out = '<meta name="claude:viewport-fit-sides" content="cover">\n' + title + "\n" + style + "\n" + body + "\n"
(here / "claude-page.html").write_text(out, encoding="utf8")
print("wrote claude-page.html,", len(out), "bytes")
