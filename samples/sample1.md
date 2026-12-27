# Markdown Test Document

Welcome to your **offline Markdown viewer**! If you can read this with clean formatting, your local server and `marked.min.js` setup are working properly.

---

## Text Formatting & Lists

Here is a quick check of inline styles:
* **Bold text** for emphasis
* *Italic text* for subtle notes
* `Inline code` for filenames like `mdserve.py`
* ~~Strikethrough~~ for completed items

### Numbered Checklist
1. Download `marked.min.js`
2. Transfer `mdserve.py` and `marked.min.js` to the air-gapped PC
3. Start the server and open `http://127.0.0.1:8000`

---

## Blockquote

> "Simplicity is prerequisite for reliability."  
> — Edsger W. Dijkstra

---

## Code Block

```python
def greet(name: str) -> str:
    return f"Hello, {name}! Everything is running offline."

print(greet("World"))
```

---

## Table Rendering

| Component | Status | Network Required |
| :--- | :---: | :---: |
| `mdserve.py` | Ready | No |
| `marked.min.js` | Ready | No |
| Browser Extensions | None | No |

