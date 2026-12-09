import os
import gradio as gr
from jinja2 import Template

# 1. Đọc trực tiếp dữ liệu menu từ file README.md
def doc_menu_tu_readme(ten_file="README.md"):
    danh_sach_mon = []
    if not os.path.exists(ten_file):
        return danh_sach_mon

    with open(ten_file, "r", encoding="utf-8") as f:
        for dong in f:
            dong = dong.strip()
            if "|" in dong:
                phan_tach = [x.strip() for x in dong.split("|")]
                if len(phan_tach) >= 2 and phan_tach[1].isdigit():
                    danh_sach_mon.append({
                        "ten": phan_tach[0],
                        "gia": int(phan_tach[1]),
                        "anh": phan_tach[2] if len(phan_tach) > 2 else ""
                    })
    return danh_sach_mon

menu_data = doc_menu_tu_readme("README.md")

# 2. Đọc giao diện từ templates/index.html và đổ dữ liệu menu vào
with open("templates/index.html", "r", encoding="utf-8") as f:
    html_template = f.read()

html_hoan_chinh = Template(html_template).render(menu=menu_data)

# 3. Khởi chạy trang web qua link Gradio
with gr.Blocks() as demo:
    gr.HTML(html_hoan_chinh)

demo.launch(share=True)
