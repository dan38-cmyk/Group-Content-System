"""Preview Daniel's read-only component on the existing shared app, locally."""
import argparse
from http.server import ThreadingHTTPServer
import importlib.util
import os
from pathlib import Path
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--shared-checkout', required=True, type=Path)
    parser.add_argument('--port', default=8092, type=int)
    args = parser.parse_args()
    if os.name == 'nt' and not sys.flags.utf8_mode:
        parser.error('On Windows run python -X utf8 component/preview.py with the same arguments.')
    shared = args.shared_checkout.resolve()
    runtime = Path(__file__).resolve().parents[1] / 'runtime'
    runtime.mkdir(exist_ok=True)
    os.environ['LTL_DB'] = str(runtime / 'component-preview.sqlite3')
    os.environ['BASE_PATH'] = ''
    sys.path.insert(0, str(shared / 'app'))
    spec = importlib.util.spec_from_file_location('lecture_server', shared / 'app/server.py')
    server = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(server)
    component = Path(__file__).resolve().parent

    class Handler(server.Handler):
        def do_GET(self):
            path = self.path.split('?', 1)[0]
            files = {'/review.html': ('review.html', 'text/html'),
                     '/reader-review.js': ('reader-review.js', 'text/javascript'),
                     '/reader-review.css': ('reader-review.css', 'text/css'),
                     '/reader-sample.json': ('reader-sample.json', 'application/json')}
            if path in files:
                name, ctype = files[path]
                data = (component / name).read_text(encoding='utf-8')
                if ctype == 'application/json':
                    import json
                    return self.send(200, json.loads(data))
                return self.send(200, data, ctype)
            return super().do_GET()

    httpd = ThreadingHTTPServer(('127.0.0.1', args.port), Handler)
    print(f'Component: http://127.0.0.1:{args.port}/review.html', flush=True)
    print(f'Teacher test workspace: http://127.0.0.1:{args.port}/', flush=True)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()


if __name__ == '__main__':
    main()
