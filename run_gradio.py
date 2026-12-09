import gradio as gr
from backend import doc_menu_tu_readme

# Đọc menu từ README.md
menu_data = doc_menu_tu_readme("README.md")

# Đọc nội dung giao diện HTML đẹp từ file templates/index.html
with open("templates/index.html", "r", encoding="utf-8") as f:
    html_template = f.read()

# Thay thế dữ liệu Jinja2 bằng dữ liệu thực tế từ README.md
import json
from jinja2 import Template
html_hoan_chinh = Template(html_template).render(menu=menu_data)

# Nhúng toàn bộ trang web HTML/Tailwind vào Gradio
with gr.Blocks() as demo:
    gr.HTML(html_hoan_chinh)

demo.launch(share=True)
