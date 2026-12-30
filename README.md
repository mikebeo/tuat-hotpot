# HOTPOT MENU
Restaurant Management System · Streamlit + Python + SQLite

## Tính năng MVP
- Đăng nhập Admin/Manager/Staff và phân quyền cơ bản.
- Hash mật khẩu bằng bcrypt.
- Dashboard doanh thu, số hóa đơn, số bàn đang phục vụ.
- POS: mở bàn, tạo đơn, thêm món, ghi chú, gửi bếp, thanh toán.
- Quản lý trạng thái bàn.
- Kitchen Display: New → Preparing → Ready → Served.
- Quản lý menu: xem và thêm món.
- Báo cáo doanh thu, tải CSV.
- Chatbot Gemini (tùy chọn).

## Chạy local
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

Thiết lập biến môi trường (Windows PowerShell):
```powershell
$env:ADMIN_USERNAME="admin"
$env:ADMIN_PASSWORD="ThayBangMatKhauDaiVaRieng"
$env:GEMINI_API_KEY="YOUR_GEMINI_API_KEY"
```

Chạy ứng dụng:
```bash
streamlit run app.py
```

Lần chạy đầu tiên sẽ tự tạo 20 bàn, danh mục, món mẫu và tài khoản Admin nếu ADMIN_PASSWORD đã được cấu hình.

## Deploy Streamlit Community Cloud
1. Đẩy source lên GitHub (không đẩy secrets hoặc file database thật).
2. Tạo app trên Streamlit Community Cloud, chọn `app.py`.
3. Vào Settings → Secrets, khai báo:
```toml
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "a-long-unique-password"
GEMINI_API_KEY = "your-gemini-api-key"
```
4. Deploy.

## Lưu ý database khi deploy
SQLite file `hotpot_menu.db` được tạo cạnh source. Filesystem của môi trường cloud có thể không bền vững qua reboot/redeploy và không phù hợp nhiều instance đồng thời. Bản MVP này phù hợp chạy local hoặc demo. Nếu cần dữ liệu sản xuất lâu dài, hãy chuyển database sang dịch vụ lưu trữ persistent hoặc PostgreSQL; không nên lưu dữ liệu kinh doanh quan trọng trên filesystem tạm thời.

## Giới hạn hiện tại
- Mẫu dữ liệu món ăn và giá chỉ để demo, cần thay bằng menu thực tế.
- Không có tích hợp máy in hóa đơn, QR order, cổng thanh toán hoặc đồng bộ realtime.
- Chức năng đặt bàn và tồn kho mới nằm trong lộ trình, chưa triển khai.
- Cần bổ sung quản lý nhân viên, đổi/reset mật khẩu, rate limit đăng nhập, backup/restore và kiểm thử nghiệp vụ trước khi dùng thật.
- VAT/phí dịch vụ là tham số do người vận hành nhập, không phải tư vấn thuế.
