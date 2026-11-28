"""Serve only the two registered, unchanged classroom-style profiling reports."""
import json

from flask import Response, abort

from multi_hazard_weather_monitoring.dashboard_gold import contained, digest


def register_profiles(app, root):
    @app.server.get('/profiles/<name>')
    def profile(name):
        try:
            config = json.loads(contained(root, 'config/workshop4_profiles.json').read_text())
            item = config['reports'].get(name)
            if item is None:
                abort(404)
            body = contained(root, item['path']).read_bytes()
            if digest(body) != item['sha256']:
                abort(409, description='Registered profile checksum mismatch.')
        except (OSError, ValueError, KeyError):
            abort(404, description='Registered profile unavailable.')
        return Response(body, mimetype='text/html', headers={'Cache-Control': 'no-store'})
