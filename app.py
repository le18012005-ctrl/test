import gradio as gr
import os

# 1. Hàm đọc danh sách món từ file README.md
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
                    ten = phan_tach[0]
                    gia = int(phan_tach[1])
                    anh = phan_tach[2] if len(phan_tach) > 2 else ""
                    danh_sach_mon.append({"ten": ten, "gia": gia, "anh": anh})
    return danh_sach_mon

menu_data = doc_menu_tu_readme("README.md")

# 2. Hàm tính tiền và tạo hóa đơn
def xu_ly_dat_hang(ten_khach, ghi_chu, *so_luong_cac_mon):
    if not ten_khach.strip():
        return "⚠️ Vui lòng nhập tên của bạn trước khi đặt hàng!"
    
    tong_tien = 0
    chi_tiet_don = []
    
    for i, sl in enumerate(so_luong_cac_mon):
        if sl and sl > 0:
            mon = menu_data[i]
            thanh_tien = mon["gia"] * int(sl)
            tong_tien += thanh_tien
            chi_tiet_don.append(f"- **{mon['ten']}** (x{int(sl)}): `{thanh_tien:,} VNĐ`")
            
    if not chi_tiet_don:
        return "⚠️ Giỏ hàng đang trống! Hãy chọn ít nhất 1 ly nước nhé."
    
    hoa_don = f"### 🧾 HÓA ĐƠN ĐẶT NƯỚC\n"
    hoa_don += f"- **Khách hàng:** {ten_khach}\n"
    hoa_don += f"- **Ghi chú:** {ghi_chu if ghi_chu else 'Không có'}\n\n"
    hoa_don += "---\n"
    hoa_don += "\n".join(chi_tiet_don) + "\n\n"
    hoa_don += "---\n"
    hoa_don += f"### 💰 TỔNG CỘNG: `{tong_tien:,} VNĐ`\n\n"
    hoa_don += "✅ *Đơn hàng đã được gửi tới quầy pha chế!*"
    return hoa_don

# 3. Giao diện Web bán nước
with gr.Blocks(theme=gr.themes.Soft()) as web_ban_nuoc:
    gr.Markdown("# 🧋 TIỆM NƯỚC ONLINE\n*Dữ liệu đọc trực tiếp từ file README.md trên GitHub*")
    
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
        fn=xu_ly_dat_hang,
        inputs=[ten_khach, ghi_chu] + inputs_so_luong,
        outputs=ket_qua 
    )

if __name__ == "__main__":
    web_ban_nuoc.launch(share=True)
