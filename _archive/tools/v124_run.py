import os, sys, subprocess, threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.join(ROOT, 'assets'))
class H(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
class S(ThreadingHTTPServer):
    def handle_error(self, request, client_address): pass
srv = S(('127.0.0.1', 8899), H)
th = threading.Thread(target=srv.serve_forever, daemon=True); th.start()
print('server up on 8899', flush=True)
env = dict(os.environ, NODE_PATH='/opt/yb/runtimes/node/24/lib/node_modules')
r = subprocess.run(['node', os.path.join(ROOT, 'tools', 'v124_browser.cjs')],
                   cwd=ROOT, env=env, capture_output=True, text=True, timeout=600)
print(r.stdout[-12000:], flush=True)
if r.stderr: print('STDERR:', r.stderr[-4000:], flush=True)
print('node rc =', r.returncode, flush=True)
srv.shutdown(); srv.server_close()
sys.exit(r.returncode)
