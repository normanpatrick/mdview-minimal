A barebone minimalist way to view markdown files in a browser. No fuss, just point to `http://localhost:$PORT` and select a md file to view.

```
python mdserve.py -h
usage: mdserve.py [-h] -a ASSETS [-d DIRECTORY] [-p PORT]

Serve a local directory of Markdown files offline with LaTeX support.

options:
  -h, --help            show this help message and exit
  -a ASSETS, --assets ASSETS
                        Directory containing marked & KaTeX JS/CSS files
  -d DIRECTORY, --directory DIRECTORY
                        Markdown directory to serve (default: current)
  -p PORT, --port PORT  Localhost port (default: 8000)
```

## Notes
```
curl -L "https://cdn.jsdelivr.net/npm/marked@18.4.4/lib/marked.umd.min.js" -o marked.min.js

BASE="https://cdn.jsdelivr.net/npm"

curl -L "${BASE}/katex@0.16.11/dist/katex.min.css" -o katex.min.css
curl -L "${BASE}/katex@0.16.11/dist/katex.min.js" -o katex.min.js
curl -L "${BASE}/katex@0.16.11/dist/contrib/auto-render.min.js" -o auto-render.min.js
curl -L "${BASE}/marked-katex-extension@5.1.4/lib/index.umd.js" -o marked-katex-extension.min.js
```

## TODOS
* Consider adding katex .woff2 fonts
