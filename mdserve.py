import argparse
import dataclasses
import functools
import html
import http.server
import urllib.parse
from pathlib import Path

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>{title}</title>
  <style>{katex_css}</style>
  <style>
    body {{ font-family: system-ui, sans-serif; max-width: 800px; margin: 2rem auto; padding: 0 1rem; line-height: 1.6; color: #222; }}
    pre {{ background: #f4f4f4; padding: 1rem; overflow-x: auto; border-radius: 6px; }}
    code {{ background: #f4f4f4; padding: 0.2rem 0.4rem; border-radius: 4px; }}
    table {{ border-collapse: collapse; width: 100%; }}
    th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
  </style>
</head>
<body>
  <div id="content"></div>
  <script id="raw-md" type="text/plain">{raw_md}</script>
  <script>{marked_js}</script>
  <script>{katex_js}</script>
  <script>{marked_katex_js}</script>
  <script>
    marked.use(markedKatex({{ throwOnError: false, nonStandard: true }}));
    const raw = document.getElementById('raw-md').textContent;
    document.getElementById('content').innerHTML = marked.parse(raw);
  </script>
</body>
</html>"""


@dataclasses.dataclass(frozen=True)
class FrontendAssets:
    """Holds the in-memory JS and CSS bundles needed to render Markdown + LaTeX."""
    marked_js: str
    katex_css: str
    katex_js: str
    marked_katex_js: str

    @classmethod
    def from_directory(cls, assets_dir: Path) -> "FrontendAssets":
        if not assets_dir.is_dir():
            raise NotADirectoryError(f"Assets directory does not exist: {assets_dir}")

        required = {
            "marked_js": assets_dir / "marked.min.js",
            "katex_css": assets_dir / "katex.min.css",
            "katex_js": assets_dir / "katex.min.js",
            "marked_katex_js": assets_dir / "marked-katex-extension.min.js",
        }

        missing = [str(p) for p in required.values() if not p.is_file()]
        if missing:
            raise FileNotFoundError(f"Missing required asset file(s):\n  " + "\n  ".join(missing))

        return cls(**{key: path.read_text(encoding="utf-8") for key, path in required.items()})


class MarkdownRequestHandler(http.server.SimpleHTTPRequestHandler):
    """Serves directory listings normally and renders Markdown files as HTML."""

    def __init__(self, *args, directory: str, assets: FrontendAssets, **kwargs):
        self.assets = assets
        super().__init__(*args, directory=directory, **kwargs)

    def do_GET(self) -> None:
        fs_path = self._resolve_request_path()
        if fs_path.is_file() and fs_path.suffix.lower() in {".md", ".markdown"}:
            self._serve_markdown(fs_path)
        else:
            super().do_GET()

    def _resolve_request_path(self) -> Path:
        clean_url = urllib.parse.unquote(self.path.split("?", 1)[0])
        return Path(self.translate_path(clean_url))

    def _serve_markdown(self, file_path: Path) -> None:
        page_bytes = render_markdown_page(file_path, self.assets)
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(page_bytes)))
        self.end_headers()
        self.wfile.write(page_bytes)


def render_markdown_page(file_path: Path, assets: FrontendAssets) -> bytes:
    """Wraps raw Markdown file contents into a self-contained HTML document."""
    raw_md = file_path.read_text(encoding="utf-8").replace("</script>", "<\\/script>")
    rendered = HTML_TEMPLATE.format(
        title=html.escape(file_path.name),
        raw_md=raw_md,
        marked_js=assets.marked_js,
        katex_css=assets.katex_css,
        katex_js=assets.katex_js,
        marked_katex_js=assets.marked_katex_js,
    )
    return rendered.encode("utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Serve a local directory of Markdown files offline with LaTeX support.")
    parser.add_argument("-a", "--assets", type=Path, required=True, help="Directory containing marked & KaTeX JS/CSS files")
    parser.add_argument("-d", "--directory", type=Path, default=Path.cwd(), help="Markdown directory to serve (default: current)")
    parser.add_argument("-p", "--port", type=int, default=8000, help="Localhost port (default: 8000)")
    return parser.parse_args()


def run_server(directory: Path, assets_dir: Path, port: int) -> None:
    if not directory.is_dir():
        raise NotADirectoryError(f"Markdown directory does not exist: {directory}")

    assets = FrontendAssets.from_directory(assets_dir)
    handler = functools.partial(
        MarkdownRequestHandler,
        directory=str(directory.resolve()),
        assets=assets,
    )

    server = http.server.ThreadingHTTPServer(("127.0.0.1", port), handler)
    print(f"Serving {directory.resolve()} at http://127.0.0.1:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down server.")
        server.server_close()


def main() -> None:
    args = parse_args()
    run_server(directory=args.directory, assets_dir=args.assets, port=args.port)


if __name__ == "__main__":
    main()
