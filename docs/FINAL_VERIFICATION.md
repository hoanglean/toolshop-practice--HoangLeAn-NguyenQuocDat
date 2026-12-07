# Hồ sơ kiểm chứng đồ án Toolshop

## Phạm vi bản nộp

- Suite mặc định thu thập 64 ca. Ví dụ trước khi chuyển sang Page Object nằm trong `examples/`. Bài clinic có thể chạy riêng.
- Các ca thêm hàng trên UI và BDD dùng tài khoản test của nhóm qua `logged_in_page`. Mỗi ca mở context mới. Các ca API tạo giỏ mới và truyền Bearer token.
- Contact có ca từ chối tệp có nội dung và ca gửi tệp 0 byte. Ca thứ hai giả lập cả API tạo tin nhắn và API tải tệp. Test kiểm tra tên và byte của tệp trong request multipart, sau đó xác nhận giao diện hiện lời cảm ơn. Kết quả xác nhận luồng trình duyệt với API giả lập.

## Cách kiểm tra lại

Thiết lập các biến môi trường theo [README](../README.md#3-hướng-dẫn-cài-đặt-và-chạy).

```powershell
python -m pytest --collect-only -q
python -m pytest -n 2 --browser chromium -q
python -m pytest clinic -n 2 -q
```

Trên [GitHub Actions](https://github.com/hoanglean/toolshop-practice--HoangLeAn-NguyenQuocDat/actions/workflows/ci.yml), chọn đúng commit của PR cuối hoặc commit đã merge vào `main`. Mỗi job PROD chạy cùng suite trên Chromium, Firefox hoặc WebKit. Job BUGGY giữ nguyên các kỳ vọng, dùng cấu hình bản có lỗi và tải báo cáo `report-buggy` ngay cả khi test fail. Fixture bỏ qua ca API giỏ hàng vì bản BUGGY không có `/carts`.

Đối chiếu sáu lỗi riêng biệt với [báo cáo lỗi](BUG_REPORT.md). Các test lặp lại cùng một hành vi sai chỉ tính một lỗi. Khi so kết quả, tách lỗi ứng dụng, khác biệt môi trường và lỗi thiết lập fixture.

## Lịch sử CI

| Pull request | Nội dung kiểm chứng | Lượt CI |
|---|---|---|
| [#3](https://github.com/hoanglean/toolshop-practice--HoangLeAn-NguyenQuocDat/pull/3) | BDD và smoke trên ba trình duyệt | [44998704523](https://github.com/hoanglean/toolshop-practice--HoangLeAn-NguyenQuocDat/actions/runs/44998704523) |
| [#4](https://github.com/hoanglean/toolshop-practice--HoangLeAn-NguyenQuocDat/pull/4) | Toàn bộ suite PROD và regression BUGGY | [46527131804](https://github.com/hoanglean/toolshop-practice--HoangLeAn-NguyenQuocDat/actions/runs/46527131804) |
| [#5](https://github.com/hoanglean/toolshop-practice--HoangLeAn-NguyenQuocDat/pull/5) | UI bắt buộc và phân loại lại ca phân trang | [47508961897](https://github.com/hoanglean/toolshop-practice--HoangLeAn-NguyenQuocDat/actions/runs/47508961897) |
