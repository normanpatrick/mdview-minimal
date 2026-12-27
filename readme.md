A barebone minimalist way to view markdown files in a browser.

```
curl -L "https://cdn.jsdelivr.net/npm/marked@18.4.4/lib/marked.umd.min.js" -o marked.min.js

BASE="https://""cdn.jsdelivr.net/npm"

curl -L "${BASE}/katex@0.16.11/dist/katex.min.css" -o katex.min.css
curl -L "${BASE}/katex@0.16.11/dist/katex.min.js" -o katex.min.js
curl -L "${BASE}/katex@0.16.11/dist/contrib/auto-render.min.js" -o auto-render.min.js
curl -L "${BASE}/marked-katex-extension@5.1.4/lib/index.umd.js" -o marked-katex-extension.min.js
```

## TODOS
* Consider adding katex .woff2 fonts
