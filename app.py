import os
import requests
import base64
import io
import tempfile
import uuid
from pathlib import Path
from PIL import Image
import gradio as gr

API_URL = "https://api.stability.ai/v1/generation/stable-diffusion-xl-1024-v1-0/text-to-image"

ALLOWED_SIZES = [
    "1024x1024",
    "1152x896",
    "1216x832",
    "1344x768",
    "1536x640",
    "640x1536",
    "768x1344",
    "832x1216",
    "896x1152",
]

def call_stability(prompt: str, width=1024, height=1024, samples=1):
    api_key = "sk-sSjBmvuo0KnvSsoBhiTtI2PFwAkHih5G98mvM9Wf3TRVyLY3"
    if not api_key:
        return None, None, "Missing API key. Set STABILITY_API_KEY environment variable."

    dim = f"{width}x{height}"
    if dim not in ALLOWED_SIZES:
        return None, None, f"Invalid resolution {dim}. Allowed: {', '.join(ALLOWED_SIZES)}"

    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    payload = {"text_prompts": [{"text": prompt}], "height": height, "width": width, "samples": samples}

    try:
        resp = requests.post(API_URL, headers=headers, json=payload, timeout=120)
    except Exception as e:
        return None, None, f"Network error: {e}"

    if resp.status_code != 200:
        try:
            detail = resp.json()
        except Exception:
            detail = resp.text
        return None, None, f"API error {resp.status_code}: {detail}"

    try:
        data = resp.json()
        b64 = data["artifacts"][0]["base64"]
        img_bytes = base64.b64decode(b64)
        img = Image.open(io.BytesIO(img_bytes)).convert("RGB")
    except Exception as e:
        return None, None, f"Failed to decode image: {e}"

    tmp_dir = Path(tempfile.gettempdir())
    fname = tmp_dir / f"monercanva_{uuid.uuid4().hex}.png"
    try:
        img.save(fname, format="PNG")
    except Exception as e:
        return img, None, f"Image generated but failed to save: {e}"

    return img, str(fname), None

css = """
/* MonerCanva — cleaner, modern, minimal */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');

:root{
  --bg-0: #061221;
  --bg-1: linear-gradient(180deg,#071229,#0b1b2b);
  --card: rgba(255,255,255,0.03);
  --muted: #9fb4c8;
  --accent-from: #6ee7b7;
  --accent-to: #60a5fa;
  --accent-text: #042022;
  --glass-border: rgba(255,255,255,0.04);
  --shadow: 0 10px 30px rgba(2,6,23,0.65);
}

body, html {
  height: 100%;
  margin: 0;
  background: var(--bg-1);
  color: #eaf6ff;
  font-family: "Inter", system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial;
  -webkit-font-smoothing:antialiased;
  -moz-osx-font-smoothing:grayscale;
}

.gradio-container { padding: 28px 20px; }

/* App wrapper */
.app {
  max-width: 1100px;
  margin: 28px auto;
  background: linear-gradient(180deg, rgba(255,255,255,0.02), rgba(255,255,255,0.01));
  border-radius: 14px;
  padding: 20px;
  box-shadow: var(--shadow);
  border: 1px solid var(--glass-border);
  overflow: hidden;
}

/* Header */
.header {
  display:flex;
  align-items:center;
  gap:14px;
  margin-bottom:16px;
}
.logo {
  width:auto;
  height:48px;
  border-radius:10px;
  display:flex;
  align-items:center;
  justify-content:center;
  font-weight:700;
  color:var(--accent-text);
  background: linear-gradient(135deg,var(--accent-from),var(--accent-to));
  box-shadow: 0 6px 18px rgba(45,120,110,0.12);
  font-size:18px;
}
.title { font-size:18px; font-weight:700; margin:0; }
.subtitle { color:var(--muted); font-size:13px; margin-top:3px; }

/* Layout grid */
.grid {
  display:grid;
  grid-template-columns: 1fr 520px;
  gap:18px;
}
@media (max-width:920px){ .grid { grid-template-columns: 1fr; } }

/* Cards */
.card {
  background: transparent;
  padding:14px;
  border-radius:10px;
  border: 1px solid rgba(255,255,255,0.02);
  min-height:120px;
}

/* Inputs */
.gr-textbox textarea {
  border-radius:10px !important;
  background: rgba(255,255,255,0.02) !important;
  color: #eaf6ff !important;
  border: 1px solid rgba(255,255,255,0.03) !important;
  padding:12px !important;
  box-shadow: none !important;
}

/* Dropdown / Slider tweaks */
.gr-dropdown, .gr-slider {
  border-radius:8px !important;
}

/* Buttons */
.btn, .gr-button {
  background: linear-gradient(90deg,var(--accent-from),var(--accent-to)) !important;
  color: var(--accent-text) !important;
  border-radius:10px !important;
  padding:9px 14px !important;
  font-weight:600 !important;
  box-shadow: 0 8px 24px rgba(60,140,150,0.12) !important;
  border: none !important;
}
.gr-button:hover, .btn:hover {
  transform: translateY(-2px);
  filter: brightness(1.03);
  transition: all 160ms ease;
}

/* Result image */
.gr-image, .gradio-image {
  border-radius:10px;
  border: 1px solid rgba(255,255,255,0.03);
  background: linear-gradient(180deg, rgba(0,0,0,0.25), rgba(0,0,0,0.1));
  box-shadow: 0 12px 30px rgba(0,0,0,0.55);
}

/* File download control */
.gr-file {
  margin-top:10px;
  border-radius:8px;
  background: rgba(255,255,255,0.02);
  color: var(--muted);
  padding:8px;
  border: 1px dashed rgba(255,255,255,0.03);
}

/* Status and tips */
.small { font-size:13px; color:var(--muted); }
.status-success { color:#86efac; }
.status-error { color:#fb7185; }

/* Footer */
.footer { text-align:center; color:var(--muted); font-size:12px; margin-top:14px; }

/* Focus states */
input:focus, textarea:focus, select:focus {
  outline: none;
  box-shadow: 0 6px 18px rgba(96,165,250,0.08);
  border-color: rgba(96,165,250,0.18) !important;
}
"""
with gr.Blocks(css=css, title="MonerCanva • Text to Image") as demo:
    gr.HTML('<div class="app">')
    with gr.Row(elem_classes="header"):
        gr.HTML('<div class="logo">MonerCanva</div>')
        gr.Markdown('<div><div class="title">MonerCanva</div><div class="subtitle">Generate images from text (Stable Diffusion)</div></div>')

    gr.HTML('<div class="grid">')

    with gr.Column(elem_classes="card"):
        prompt = gr.Textbox(lines=4, placeholder="Describe your image, e.g. 'A serene mountain lake at sunrise, cinematic'", label="Prompt")
        with gr.Row():
            res = gr.Dropdown(choices=ALLOWED_SIZES, value="1024x1024", label="Resolution")
            samples = gr.Slider(1, 4, value=1, step=1, label="Samples")
        with gr.Row():
            generate = gr.Button("Generate", elem_classes=["btn"])
            clear = gr.Button("Clear")
       

    with gr.Column(elem_classes="card"):
        out_image = gr.Image(type="pil", label="Result")
        download = gr.File(label="Download PNG")
        status = gr.HTML("<div class='small'>Ready</div>")

    gr.HTML('</div>')  # close grid
    gr.HTML('<div style="text-align:center; margin-top:12px;" class="small">Built with MonerCanva</div>')
    gr.HTML('</div>')  # close app

    def generate_fn(prompt_text, size_str, samples_n):
        if not prompt_text or not prompt_text.strip():
            return None, None, "<div style='color:#f87171'>Enter a prompt.</div>"
        try:
            w, h = map(int, size_str.split("x"))
        except Exception:
            return None, None, "<div style='color:#f87171'>Invalid resolution.</div>"

        img, fpath, err = call_stability(prompt_text, width=w, height=h, samples=samples_n)
        if err:
            return None, None, f"<div style='color:#f87171'>{err}</div>"
        return img, fpath, "<div style='color:#86efac'>Done — download available.</div>"

    generate.click(generate_fn, inputs=[prompt, res, samples], outputs=[out_image, download, status])
    clear.click(lambda: (gr.update(value=""), gr.update(value=None), gr.update(value=None)), inputs=None, outputs=[prompt, out_image, download])

if __name__ == "__main__":
    tmp = tempfile.gettempdir()
    demo.launch(server_name="127.0.0.1", server_port=7860, share=False, allowed_paths=[tmp])
# ...existing code...