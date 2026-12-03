@echo off
REM v1.28 - refresh sitemap.xml and stamp TODAY only for HTML files really changed.
REM Run after copying the package into the repo and before "git add".
REM gen_sitemap.py refuses to stamp more than 40 pages (MAX_STAMP guard).
setlocal
cd /d "%~dp0.."
python tools\gen_sitemap.py --stamp-from-git
echo Done. Check: git diff -- assets/sitemap.xml
