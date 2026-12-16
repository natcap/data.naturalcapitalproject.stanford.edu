"""Middleware.

app/middleware.py

"""

import re
from urllib.parse import parse_qs

# titiler 2.0 removed the @{scale}x tile suffix in favor of a ``tilesize``
# query parameter.  We still need to support the suffix because the "Embed
# this layer into your website" snippet in CKAN has handed out URLs like
# .../tiles/WebMercatorQuad/{z}/{x}/{y}@2x and those are now on other people's
# websites.  titiler <2.0 allowed scales of 1-4 and always used 256*scale.
TILE_SCALE_PATTERN = re.compile(
    r"^(?P<tile>.*/tiles/[^/]+/\d+/\d+/\d+)@(?P<scale>[1-4])x(?P<format>\.\w+)?$"
)


class TileScaleMiddleware:
    """Rewrite tile requests with an @{scale}x suffix to use ``tilesize``.

    This is a rewrite rather than a redirect so that we don't add a round trip
    to every tile request from an embedded map.
    """

    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] == "http":
            match = TILE_SCALE_PATTERN.match(scope["path"])
            if match:
                path = match["tile"] + (match["format"] or "")
                query_string = scope["query_string"]
                # An explicit tilesize wins over the suffix.
                if "tilesize" not in parse_qs(query_string.decode("latin-1")):
                    tilesize = f"tilesize={int(match['scale']) * 256}".encode()
                    query_string = (
                        query_string + b"&" + tilesize if query_string
                        else tilesize)
                scope = dict(
                    scope, path=path, raw_path=path.encode(),
                    query_string=query_string)

        await self.app(scope, receive, send)
