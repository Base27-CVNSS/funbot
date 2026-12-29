# FunBot · Robot hiện diện từ xa bằng iPhone

**Long Ngo phát triển · Mã nguồn phục vụ học tập.**

[**Mở sổ tay DIY tiếng Việt**](https://base27-cvnss.github.io/funbot/) · [Mẫu in 3D](docs/assets/funbot-3d.zip) · [Tải mã nguồn](https://github.com/Base27-CVNSS/funbot/archive/refs/heads/main.zip)

<img src="docs/assets/funbot.webp" alt="Hình minh họa FunBot. Đo kích thước trên phần cứng thực tế." width="350">

Dùng iPhone để quan sát, trò chuyện và thử điều khiển đế hai bánh trong cùng mạng riêng. FunBot kế thừa phần cứng, ứng dụng iOS và firmware của [RoBart](https://github.com/cryptofundsasia-code/RoBart/tree/5c519ebf123f4c895bd4fc73e289f15e524180b5). Trải nghiệm gọi và điều khiển qua trình duyệt lấy cảm hứng từ [OhmniLabs](https://ohmnilabs.zendesk.com/hc/en-us/articles/115000849233-What-do-I-need-to-connect-and-control-Ohmni). Dự án độc lập, không cần tài khoản Ohmni hay khóa API AI.

> **Chỉ thử động cơ trên giá kê cố định, hai bánh cách mặt đất.** Cần người trực ngắt nguồn độc lập. Chưa hiệu chuẩn trên xe thật. WebRTC không bảo đảm lệnh dừng tới nơi, STOP không phanh tức thời. BLE chưa có xác thực bổ sung. Không chở người hoặc chạy tự do.

## Giấy phép

| Thành phần | Phạm vi |
|---|---|
| [MIT © 2026 Long Ngo](docs/LICENSE-MIT.txt) | Giao diện sổ tay viết độc lập (index.html, docs/index.html, docs/guide.css, docs/guide.js, docs/assets/icon.svg) và [mô phỏng hai bánh](docs/lab.js). |
| [GNU GPL v3](LICENSE) | Các thành phần RoBart và bản sửa đổi, bao gồm ứng dụng iOS, firmware, mã điều khiển WebRTC tích hợp, công cụ đi kèm và tệp cơ khí gốc. Giữ nguyên thông báo GPL-3.0-or-later nếu có. |
| [SIL OFL](docs/assets/OFL.txt) | Be Vietnam Pro từ Google Fonts. Các thư viện bên thứ ba giữ giấy phép riêng. |

Mục đích của dự án là học tập. Các quyền sao chép, sử dụng và phân phối tuân theo giấy phép của từng thành phần. Bắt đầu bằng [mô phỏng trên trình duyệt](https://base27-cvnss.github.io/funbot/#mo-phong) để tìm hiểu truyền động vi sai khi chưa có robot.

## Thử gọi trước khi lắp khung

1. Mở [cuộc gọi thử](https://base27-cvnss.github.io/funbot/docs/teleop/RoBartLAN.html?call) trên máy tính và Safari trên iPhone cùng Wi-Fi riêng. Dùng camera trước, màn hình hướng về người đối diện. Phải được tất cả người tham gia đồng ý.
2. Máy tính chọn **Tạo cuộc gọi → Tạo mã mời** và cấp quyền camera, micrô. Chuyển nguyên mã gửi qua kênh riêng. iPhone chọn **Nhận cuộc gọi**, dán mã rồi **Xác nhận**. Cho phép camera và micrô.
3. Chuyển mã trả lời từ iPhone về ô nhận của máy tính rồi xác nhận. Nếu trình duyệt chặn tự phát âm thanh, bấm **Phát hình và tiếng**. Bấm **Kết thúc phiên** để đóng luồng. Chế độ này không điều khiển bánh.

Cả hai đầu cần HTTPS hoặc localhost. Mã SDP chứa thông tin kết nối, không đăng công khai. Không có STUN/TURN, máy chủ báo hiệu hoặc ghi âm cuộc gọi trong trang. Hai thiết bị cần nhìn thấy nhau trong mạng. Mạng khách cách ly máy có thể không dùng được.

## Mở sổ tay cục bộ

Mở trực tiếp [docs/index.html](docs/index.html) sau khi giải nén ZIP, hoặc dùng Python 3 từ thư mục gốc.

```sh
python3 -m http.server 8080 --bind 127.0.0.1 --directory docs
```

Truy cập [sổ tay](http://127.0.0.1:8080/) trên chính máy tính. Lệnh này chỉ phục vụ máy đang chạy Python. Với thử nghiệm hai thiết bị, dùng phiên bản HTTPS trên từng thiết bị.

## Cấu hình thử bánh

| Bước | Thao tác |
|---|---|
| 1. Vật tư | iPhone có LiDAR, iOS 17.5+, Mac cài Xcode, Feather nRF52832 Bluefruit LE, hai RioRand 350 W, hai động cơ BLDC Hall, bánh tự lựa, khung 2020, nguồn có bảo vệ và giá kê. |
| 2. Khung | Xem [14 tệp STL và 3MF](parts/). Gá 0° hoặc 15°, cố định iPhone ngang, camera sau nhìn về trước. Hình minh họa không theo tỉ lệ. |
| 3. Dây tín hiệu | DIR / BRAKE / STOP / PWM bên trái A0 / A1 / A2 / A3, bên phải 11 / 7 / 15 / 16. Đối chiếu [sơ đồ](docs/Schematic.txt) và mức điện áp từng bo trước khi nối. Không cấp trực tiếp pin xe cho Feather. |
| 4. Feather | Trong Arduino IDE cài Adafruit nRF52 và nRF52_PWM. Chọn đúng Feather nRF52832. Mở [sketch](hoverboard/hoverboard.ino), Verify và Upload khi phần động lực cách ly. Kiểm tra “Setup complete” ở 115200 baud. |
| 5. iOS | Mở [RoBart.xcodeproj](ios/RoBart/RoBart.xcodeproj) trên Mac. Chọn Team, đổi Bundle ID, kiểm tra target Watch nếu Xcode yêu cầu, chạy scheme RoBart trên máy thật. Cho phép camera, Bluetooth và mạng cục bộ. Chọn vai trò Robot. |
| 6. WebRTC | Máy tính mở [bàn điều khiển](http://127.0.0.1:8080/teleop/RoBartLAN.html). iPhone mở WebRTC trong ứng dụng. Trao đổi mã mời và trả lời. Xác minh ảnh, kiểm tra STOP và chỉ mở khóa tại iPhone khi người trực đã sẵn sàng. Giữ để quay, nhả để dừng. |

Muốn đàm thoại kèm điều khiển, chọn gửi hình và tiếng trước khi tạo mã. Trên iPhone chọn cho phép đàm thoại trước khi xác nhận. Máy tính nhận chuỗi ảnh từ camera sau ARKit, màn hình iPhone phía sau hiển thị người lái. Âm thanh chiều iPhone về máy tính còn phụ thuộc quyền micrô của WKWebView. Nếu thiết bị từ chối, bỏ chọn micrô và thử lại. **DỪNG VÀ KHÓA** vẫn duy trì cuộc gọi. Đóng hẳn bảng WebRTC để kết thúc.

Mỗi phiên mở khóa kéo dài tối đa 15 giây. Ảnh điều khiển cần phản hồi dưới 200 ms, lệnh ga cần làm mới trong 250 ms, watchdog trên bo là 350 ms. Ngưỡng phần mềm không phải thời gian dừng bánh. Ghi lại độ trễ thực tế khi thả nút, đóng trang, che camera, ngắt Wi-Fi, ngắt BLE và chuyển ứng dụng về nền. Không dựa vào LiDAR để phát hiện bậc thang, mép sàn hay người đứng bên cạnh.

## Kiểm tra phần mềm

```sh
c++ -std=c++17 -O2 tests/bench.cpp -o /tmp/funbot-bench && /tmp/funbot-bench
node tests/channel.cjs
swiftc ios/RoBart/RoBart/Hoverboard/PID.swift tests/PIDTests.swift -o /tmp/funbot-pid && /tmp/funbot-pid
python3 -m pip install playwright
python3 -m playwright install chromium
python3 tests/guide.py
python3 tests/teleop.py
python3 tests/call.py
```

Các thử nghiệm trình duyệt dùng cầu nối iOS mô phỏng và thiết bị âm thanh, hình ảnh ảo. Cần kiểm tra riêng bản cài iPhone, firmware và phần điện thật.

## Nguồn và thay đổi ngày 29/12/2026

- RoBart © 2024–2026 Bart Trzynadlowski. [Dự án gốc](https://github.com/trzy/RoBart), [tài liệu gốc](README-RoBart.md), [tài liệu kỹ thuật LAN của nhánh tham khảo](docs/ROBART-VI.md). Các ghi chú cũ về AI, debug và trạng thái motor có thể khác bản FunBot. Sử dụng hướng dẫn hiện hành ở trên.
- Bản FunBot do Base27-CVNSS duy trì. Giao diện web tiếng Việt, lưu tiến độ và in sổ tay, gói mẫu 3D, gọi hình WebRTC độc lập, luồng hình người lái và âm thanh tùy chọn khi thử bánh, kết thúc phiên và khóa truyền động. Đổi tên hiển thị ứng dụng, Việt hóa cài đặt, bỏ thông tin đội ký cũ, tắt tự khởi động trợ lý giọng nói và mặc định tắt ghi hình tác vụ. Không nhập khóa dịch vụ vào bản thử.
- [GPL phiên bản 3](LICENSE) theo RoBart, giữ nguyên các thông báo và giấy phép riêng của thành phần bên thứ ba. Phông [Be Vietnam Pro từ Google Fonts](https://github.com/google/fonts/tree/main/ofl/bevietnampro) được phục vụ tại chỗ theo [SIL OFL](docs/assets/OFL.txt).
- GitHub Pages dùng nội dung thư mục `docs/`. Trang hiện triển khai từ main ở thư mục gốc. Tệp index.html chuyển hướng sang docs/index.html. Nhánh gh-pages là bản xuất tĩnh của thư mục docs.

