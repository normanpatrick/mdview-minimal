# Markdown & LaTeX Test Document

Welcome to your **offline Markdown viewer**! If you can read this with clean formatting and rendered equations, your local server, `marked.min.js`, and KaTeX setup are working properly.

---

## Text Formatting & Lists

Here is a quick check of inline styles:
* **Bold text** for emphasis
* *Italic text* for subtle notes
* `Inline code` for filenames like `mdserve.py`
* ~~Strikethrough~~ for completed items

### Numbered Checklist
1. Download `marked.min.js`, `katex.min.css`, `katex.min.js`, and `marked-katex-extension.min.js`
2. Transfer `mdserve.py` and the assets folder to the air-gapped PC
3. Start the server and open `http://127.0.0.1:8000`

---

## LaTeX Math Rendering

### Inline Math & Subscripts
Einstein's mass-energy equivalence is E = mc², and the quadratic formula is $x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$.

Testing multiple underscores in a single expression to ensure Markdown italics don't interfere: $x_1 + x_2 + x_3 = \sum_{i=1}^{3} x_i$.

### Display Math Blocks

**Gaussian Integral:**

$$\int_{-\infty}^{\infty} e^{-x^2} \, dx = \sqrt{\pi}$$

**Maxwell's Equations (Differential Form):**

$$\begin{aligned} \nabla \cdot \mathbf{E} &= \frac{\rho}{\varepsilon_0} \\ \nabla \cdot \mathbf{B} &= 0 \\ \nabla \times \mathbf{E} &= -\frac{\partial \mathbf{B}}{\partial t} \\ \nabla \times \mathbf{B} &= \mu_0\mathbf{J} + \mu_0\varepsilon_0\frac{\partial \mathbf{E}}{\partial t} \end{aligned}$$

**3×3 Identity Matrix:**

$$I_3 = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}$$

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
| `katex` + extension | Ready | No |
| Browser Extensions | None | No |

