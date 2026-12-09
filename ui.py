import gradio as gr
from backend import doc_menu_tu_readme, xu_ly_dat_hang

def khoi_tao_giao_dien():
    menu_data = doc_menu_tu_readme("README.md")

    with gr.Blocks(theme=gr.themes.Soft()) as web_ban_nuoc:
        gr.Markdown("# 🧋 TIỆM NƯỚC ONLINE\n*Giao diện tách module từ file `ui.py`*")
        
        inputs_so_luong = []
        with gr.Row():
            for mon in menu_data:
                with gr.Column(scale=1, min_width=220):
                    if mon["anh"]:
                        gr.Image(value=mon["anh"], show_label=False, height=170, interactive=False)
                    gr.Markdown(f"### {mon['ten']}\n**Giá:** `{mon['gia']:,} VNĐ`")
                    sl = gr.Number(label="Số lượng", value=0, minimum=0, maximum=50, step=1)
                    inputs_so_luong.append(sl)
                    
        gr.Markdown("---")
        with gr.Row():
            with gr.Column():
                ten_khach = gr.Textbox(label="Tên của bạn", placeholder="Nhập tên khách hàng...")
                ghi_chu = gr.Textbox(label="Ghi chú pha chế", placeholder="Ví dụ: 50% đường, ít đá...")
                btn_dat = gr.Button("🛒 ĐẶT HÀNG NGAY", variant="primary")
            with gr.Column():
                ket_qua = gr.Markdown("👈 *Chọn số lượng nước và bấm Đặt hàng để nhận hóa đơn.*")
                
        btn_dat.click(
            fn=lambda ten, note, *sl: xu_ly_dat_hang(menu_data, ten, note, *sl),
            inputs=[ten_khach, ghi_chu] + inputs_so_luong,
            outputs=ket_qua
        )

    return web_ban_nuoc 
