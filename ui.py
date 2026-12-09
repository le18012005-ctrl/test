import gradio as gr
from backend import doc_menu_tu_readme, xu_ly_dat_hang

def khoi_tao_giao_dien():
    menu_data = doc_menu_tu_readme("README.md")

    with gr.Blocks(theme=gr.themes.Soft()) as web_ban_nuoc:
        gr.Markdown("# 🧋 TIỆM NƯỚC ONLINE\n*import gradio as gr
from backend import doc_menu_tu_readme, xu_ly_dat_hang

# Đoạn CSS tùy chỉnh để làm đẹp thẻ món ăn, ẩn viền thừa và tạo hiệu ứng hover
CUSTOM_CSS = """
/* Tổng thể nền và font chữ */
.gradio-container {
    font-family: 'Segoe UI', Roboto, Helvetica, Arial, sans-serif !important;
    max-width: 1200px !important;
    margin: auto !important;
}

/* Banner đầu trang */
.header-banner {
    background: linear-gradient(135deg, #d97706 0%, #92400e 100%);
    color: white;
    padding: 28px 24px;
    border-radius: 16px;
    text-align: center;
    margin-bottom: 20px;
    box-shadow: 0 10px 25px -5px rgba(217, 119, 6, 0.3);
}
.header-banner h1 {
    margin: 0;
    font-size: 2rem;
    font-weight: 800;
    letter-spacing: 0.5px;
    color: #ffffff !important;
}
.header-banner p {
    margin: 8px 0 0 0;
    font-size: 1rem;
    opacity: 0.9;
    color: #fef3c7 !important;
}

/* Thẻ từng món nước (Card) */
.drink-card {
    background: #ffffff;
    border: 1px solid #f3f4f6 !important;
    border-radius: 16px !important;
    padding: 12px !important;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05) !important;
    transition: transform 0.2s ease, box-shadow 0.2s ease !important;
}
.drink-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 12px 20px rgba(0, 0, 0, 0.1) !important;
}

/* Bo góc ảnh và ẩn các nút thừa của Gradio Image */
.drink-card img {
    border-radius: 12px !important;
    object-fit: cover !important;
}
.drink-card .icon-buttons {
    display: none !important;
}

/* Khung hóa đơn bên phải */
.order-panel {
    background: #fffbeb;
    border: 1px solid #fde68a !important;
    border-radius: 16px !important;
    padding: 18px !important;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.04) !important;
}

/* Nút đặt hàng nổi bật */
.order-btn {
    background: linear-gradient(135deg, #d97706 0%, #b45309 100%) !important;
    border: none !important;
    color: white !important;
    font-weight: 700 !important;
    font-size: 1.05rem !important;
    padding: 12px !important;
    border-radius: 12px !important;
    cursor: pointer !important;
}
.order-btn:hover {
    opacity: 0.92 !important;
}
"""

def khoi_tao_giao_dien():
    menu_data = doc_menu_tu_readme("README.md")

    # Thiết lập bảng màu cam hổ phách (Amber) ấm áp cho quán nước
    theme = gr.themes.Soft(
        primary_hue="amber",
        secondary_hue="stone",
        neutral_hue="slate",
        radius_size="lg",
    )

    with gr.Blocks(theme=theme, css=CUSTOM_CSS, title="Tiệm Nước Online") as web_ban_nuoc:
        # 1. Banner Header
        gr.HTML("""
            <div class="header-banner">
                <h1>🧋 TIỆM NƯỚC ONLINE</h1>
                <p>Pha chế tươi mới mỗi ngày • Đồng bộ menu tự động từ GitHub</p>
            </div>
        """)

        # 2. Chia bố cục chính: Trái (Menu 7 phần) - Phải (Đặt hàng 3 phần)
        with gr.Row():
            # CỘT TRÁI: DANH SÁCH ĐỒ UỐNG DẠNG LƯỚI (2 MÓN / HÀNG)
            with gr.Column(scale=7):
                gr.Markdown("## 📋 Thực Đơn Hôm Nay")
                inputs_so_luong = []

                # Chia danh sách món thành từng hàng, mỗi hàng 2 thẻ cho cân đối
                for i in range(0, len(menu_data), 2):
                    with gr.Row():
                        for mon in menu_data[i:i+2]:
                            with gr.Column(scale=1, elem_classes=["drink-card"]):
                                if mon["anh"]:
                                    gr.Image(
                                        value=mon["anh"],
                                        show_label=False,
                                        height=180,
                                        interactive=False,
                                        container=False
                                    )
                                gr.HTML(f"""
                                    <div style="padding: 6px 2px;">
                                        <div style="font-size: 1.1rem; font-weight: 700; color: #1f2937;">{mon['ten']}</div>
                                        <div style="font-size: 1rem; font-weight: 800; color: #d97706; margin-top: 4px;">{mon['gia']:,} VNĐ</div>
                                    </div>
                                """)
                                sl = gr.Number(
                                    label="Số lượng ly",
                                    value=0,
                                    minimum=0,
                                    maximum=50,
                                    step=1
                                )
                                inputs_so_luong.append(sl)

            # CỘT PHẢI: THÔNG TIN KHÁCH & HÓA ĐƠN
            with gr.Column(scale=3, elem_classes=["order-panel"]):
                gr.Markdown("## 🛒 Thông Tin Đơn Hàng")
                ten_khach = gr.Textbox(
                    label="Tên khách hàng",
                    placeholder="Ví dụ: Anh Trung..."
                )
                ghi_chu = gr.Textbox(
                    label="Ghi chú pha chế",
                    placeholder="Ví dụ: Ít đá, 50% đường, thêm trân châu...",
                    lines=2
                )
                btn_dat = gr.Button("✨ XÁC NHẬN ĐẶT NƯỚC", elem_classes=["order-btn"])
                
                gr.Markdown("---")
                ket_qua = gr.Markdown("👈 *Chọn số lượng món bên trái và bấm nút xác nhận để xem hóa đơn.*")

        # Gắn sự kiện click nút đặt hàng
        btn_dat.click(
            fn=lambda ten, note, *sl: xu_ly_dat_hang(menu_data, ten, note, *sl),
            inputs=[ten_khach, ghi_chu] + inputs_so_luong,
            outputs=ket_qua
        )

    return web_ban_nuocGiao diện tách module từ file `ui.py`*")
        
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
