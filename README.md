# Đồ án cuối kỳ — Bộ kiểm thử tự động Toolshop (Playwright + Pytest)

![CI](https://github.com/hoanglean/toolshop-practice--HoangLeAn-NguyenQuocDat/actions/workflows/ci.yml/badge.svg)

Bộ kiểm thử tự động cho website thương mại điện tử **Toolshop** sử dụng **Playwright + Pytest (Python)**, tổ chức theo **Page Object Model (POM)**, tích hợp kiểm thử UI, API (`APIRequestContext`), Route/Mocking, BDD (`pytest-bdd`), chạy CI/CD đa trình duyệt trên **GitHub Actions** và kiểm thử hồi quy phát hiện lỗi thật trên môi trường **BUGGY**.

- **Repository công khai:** https://github.com/hoanglean/toolshop-practice--HoangLeAn-NguyenQuocDat
- **Môi trường kiểm thử (PROD):** https://practicesoftwaretesting.com (API: `https://api.practicesoftwaretesting.com`)
- **Môi trường kiểm chứng lỗi (BUGGY):** https://with-bugs.practicesoftwaretesting.com (API: `https://api-with-bugs.practicesoftwaretesting.com`)
- **Báo cáo lỗi BUGGY:** [docs/BUG_REPORT.md](docs/BUG_REPORT.md) *(6 lỗi thật đã xác minh trên PROD/BUGGY + phân loại khác biệt môi trường)*
- **Hồ sơ kiểm chứng bản nộp:** [docs/FINAL_VERIFICATION.md](docs/FINAL_VERIFICATION.md)

---

## 1. Phân công công việc

| Thành viên (GitHub) | Nhiệm vụ chính | Pull Requests / Commit tiêu biểu |
|---|---|---|
| `hoanglean` | Kiến trúc Page Object (`pages/`), bộ UI smoke & regression (gồm thanh trượt giá, lọc danh mục, kiểm tra từ chối tệp đính kèm không rỗng, mở tab mới footer), API Toolshop & GitHub, Route/Mocking, BDD (`pytest-bdd`), workflow CI 3 trình duyệt + Docker Toolshop, xác minh full suite trên PROD/BUGGY | PR #1 (`c5c3c39`), PR #2 (`4fe2358`), PR #3 (`41b97a0`), `5221c22`, `dfde505` |
| `Datnguyenbin197` | Sửa 5 ca flaky trong `clinic/test_clinic.py`, siết assertion cho bộ regression bắt lỗi BUGGY (`tests/buoi4/test_b4_loose.py`), cấu hình job `buggy` trong CI, viết & chuẩn hóa báo cáo lỗi `docs/BUG_REPORT.md` kèm ảnh chụp minh chứng, xây dựng & hiệu chỉnh ca kiểm thử Contact có AI hỗ trợ (`tests/buoi4/test_b4_ai_contact.py`), review & merge PR #3 | PR #4 (`0e2c589`), `6c4ff00`, `91c7138`, `4c71f2f`, merge PR #3 (`41b97a0`) |

---

## 2. Cấu trúc dự án

```text
toolshop-practice/
├── .github/
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── workflows/ci.yml              # CI đa trình duyệt (PROD) + job regression (BUGGY)
├── pages/                            # Page Object Model (locator nằm tại đây, không assert)
│   ├── base_page.py                  # BasePage dùng chung (navbar, toast, footer GitHub, open)
│   ├── home_page.py                  # Tìm kiếm, sắp xếp, thanh trượt giá, lọc danh mục, phân trang
│   ├── product_page.py               # Chi tiết sản phẩm, chọn số lượng, thêm vào giỏ
│   ├── cart_page.py                  # Danh sách giỏ hàng, thành tiền từng dòng, tổng tiền
│   ├── login_page.py                 # Form đăng nhập và thông báo lỗi
│   ├── account_page.py               # Trang tài khoản sau đăng nhập
│   └── contact_page.py               # Form liên hệ, tải tệp đính kèm, validation
├── tests/
│   ├── ui/
│   │   ├── test_smoke.py             # 4 test UI smoke (cùng test API /status -> 5 test -m smoke)
│   │   └── test_regression.py        # UI regression, gồm slider, đính kèm tệp và mở tab mới
│   ├── buoi1/
│   │   └── test_b1_pom.py            # 9 ca UI POM (search, product, cart, login, sort)
│   ├── buoi2/
│   │   ├── test_b2_api.py            # 13 ca Toolshop REST API (APIRequestContext + JSON data-driven)
│   │   ├── test_b2_github_api.py     # 4 ca GitHub REST API (APIRequestContext)
│   │   └── test_b2_network.py        # 6 ca Route/Mocking (chặn ảnh, mock rỗng/500/giá) & storage_state
│   ├── buoi3/
│   │   ├── features/                 # search.feature, cart.feature (Scenario Outline + Examples)
│   │   └── test_b3_bdd.py            # Step definitions pytest-bdd gọi lại Page Object
│   └── buoi4/
│       ├── test_b4_loose.py          # 7 ca assertion chặt (xanh PROD; trên BUGGY: 6 đỏ do lỗi thật, test f xanh)
│       └── test_b4_ai_contact.py     # 2 ca Contact: thiếu subject (AI hỗ trợ & sửa) + từ chối tệp không rỗng
├── data/
│   └── search_keywords.json          # Dữ liệu JSON cho test data-driven API tìm kiếm
├── docs/
│   ├── BUG_REPORT.md                 # Báo cáo 6 lỗi thật trên BUGGY + phân loại khác biệt môi trường
│   ├── FINAL_VERIFICATION.md         # Hồ sơ kiểm chứng bản nộp và liên kết CI
│   ├── screenshots/                  # Ảnh minh chứng BUG-002..BUG-006 (BUG-006 chứa cả toast BUG-001)
│   ├── evidence/                     # Ảnh kết quả CI và Trace Viewer
│   └── sprint-1.md                   # Ghi chú nghiệm thu Sprint 1
├── clinic/
│   └── test_clinic.py                # 5 ca flaky clinic đã được chẩn đoán và sửa
├── examples/
│   └── b1_spaghetti.py              # Ví dụ trước khi dùng POM, nằm ngoài suite
├── toolshop/                         # Docker Compose dựng Toolshop cục bộ trong GitHub Actions
├── tools/doctor.py                   # Công cụ kiểm tra môi trường máy cá nhân
├── conftest.py                       # Fixture session/function, auth_state, đăng ký tài khoản riêng
├── pytest.ini                        # Khai báo testpaths, markers, bdd_features_base_dir
├── requirements.txt                  # Phiên bản cố định các thư viện (Python 3.12)
├── .env.example                      # Mẫu biến môi trường (BASE_URL, API_URL, ROUTE_PREFIX...)
└── .gitignore                        # Loại trừ .venv/, __pycache__/, test-results/, report*.html, .env
```

---

## 3. Hướng dẫn cài đặt và chạy

### 3.1. Cài đặt môi trường (Python 3.12)

**Windows (PowerShell):**

```powershell
git clone https://github.com/hoanglean/toolshop-practice.git
cd toolshop-practice
py -3.12 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium firefox webkit
copy .env.example .env
python tools/doctor.py
```

**macOS / Linux:**

```bash
git clone https://github.com/hoanglean/toolshop-practice.git
cd toolshop-practice
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium firefox webkit
cp .env.example .env
python tools/doctor.py
```

> **Lưu ý về biến môi trường & tài khoản:**
> - Toàn bộ URL (`BASE_URL`, `API_URL`, `GITHUB_API_URL`) và tiền tố route (`ROUTE_PREFIX`) được đọc từ biến môi trường hoặc tệp `.env` (không hard-code trong code, không commit `.env`).
> - Để tránh giới hạn 60 request/giờ của GitHub API, có thể điền personal access token vào `GITHUB_TOKEN=` trong `.env`.
> - Mọi test cần đăng nhập hoặc thay đổi dữ liệu đều dùng tài khoản sinh mới qua API trong fixture `test_user` (mật khẩu sinh ngẫu nhiên bởi `strong_password()`). Không sử dụng hoặc đổi mật khẩu các tài khoản mẫu dùng chung.

### 3.2. Các lệnh chạy kiểm thử thường dùng

```powershell
# Chạy toàn bộ bộ kiểm thử trên PROD (64 test cases)
pytest -v

# Chạy song song trên máy cá nhân bằng pytest-xdist (không dùng -n auto để tránh quá tải site công khai)
pytest -n 4

# Chạy theo marker
pytest -m smoke -v           # Bộ smoke (5 test: 4 UI + 1 API /status)
pytest -m regression -v      # Bộ regression
pytest -m api -v             # Bộ test API (APIRequestContext)
pytest -m bdd -v             # Bộ test BDD (pytest-bdd)
pytest -m ui -v              # Bộ test giao diện

# Chạy trực quan có mở trình duyệt (headed)
pytest tests/ui/test_smoke.py --headed --slowmo 300

# Xuất báo cáo HTML tự chứa, kèm trace và screenshot khi fail
pytest --tracing retain-on-failure --screenshot only-on-failure --html=report.html --self-contained-html

# Mở Trace Viewer xem lại trace của test lỗi
playwright show-trace test-results/<ten-test>/trace.zip
```

### 3.3. Chạy bộ kiểm thử trên môi trường BUGGY

Môi trường BUGGY dùng hash routing (`/#/auth/login`), không có API `/carts`, nhận schema địa chỉ cũ và lưu token ở `sessionStorage`. Bộ test xử lý toàn bộ khác biệt này qua biến môi trường và fixture trong `conftest.py` mà **không sửa code test hay assertion**:

**Windows (PowerShell):**

```powershell
$env:BASE_URL="https://with-bugs.practicesoftwaretesting.com"
$env:API_URL="https://api-with-bugs.practicesoftwaretesting.com"
$env:ROUTE_PREFIX="/#"
$env:CART_API_AVAILABLE="false"
pytest tests/buoi4 -v
```

**macOS / Linux:**

```bash
BASE_URL=https://with-bugs.practicesoftwaretesting.com \
API_URL=https://api-with-bugs.practicesoftwaretesting.com \
ROUTE_PREFIX=/# \
CART_API_AVAILABLE=false \
pytest tests/buoi4 -v
```

Mở terminal mới (hoặc xóa 4 biến môi trường trên) để quay về cấu hình PROD mặc định trong `.env`.

---

## 4. Bảng Test Case tổng hợp

Tổng cộng **64 test cases** được `pytest` thu thập. Một số dòng dưới đây gộp nhiều bộ dữ liệu. Ví dụ `examples/b1_spaghetti.py` được giữ để minh họa bài học bên ngoài bộ test chạy CI.

Các ca thêm vào giỏ trên UI và BDD dùng `logged_in_page`. Fixture tạo tài khoản riêng qua API và mở context mới từ trạng thái đăng nhập cho từng ca. Các ca giỏ hàng qua API tạo giỏ riêng và dùng Bearer token của tài khoản test.

### 4.1. Kiểm thử giao diện (UI — `tests/ui/`, `tests/buoi1/test_b1_pom.py`, `tests/buoi4/`)

| ID | Chức năng | Mô tả | Các bước thực hiện | Input data | Kết quả mong đợi |
|---|---|---|---|---|---|
| TC-UI-01 | Danh sách & Tìm kiếm | Tìm kiếm sản phẩm theo từ khóa hợp lệ (`test_search_pliers_shows_only_matching_products`) | 1. Mở trang chủ.<br>2. Nhập từ khóa vào ô tìm kiếm.<br>3. Bấm nút Search. | `pliers` | Hiển thị `search_completed`, tiêu đề chứa `pliers`, danh sách không rỗng và mọi tên sản phẩm đều chứa `pliers`. |
| TC-UI-02 | Danh sách & Tìm kiếm | Tìm kiếm không có kết quả (`test_search_without_matches_shows_empty_state`, `test_b4_c`) | 1. Mở trang chủ.<br>2. Nhập từ khóa không tồn tại.<br>3. Bấm nút Search. | `zzz-no-such-tool` | Số lượng sản phẩm bằng `0`, hiển thị thông báo `"There are no products found."`. |
| TC-UI-03 | Danh sách & Sắp xếp | Sắp xếp sản phẩm theo giá tăng dần và giảm dần (`test_catalogue_sorts_prices_in_both_directions`) | 1. Mở trang chủ.<br>2. Chọn kiểu sắp xếp ở dropdown Sort.<br>3. Chờ `sorting_completed` và đọc danh sách giá. | `price,asc`, `price,desc` | Danh sách có nhiều hơn 1 sản phẩm và giá hiển thị đúng thứ tự tăng/giảm tương ứng. |
| TC-UI-04 | Bộ lọc — Thanh trượt | Lọc sản phẩm bằng thanh trượt giá tối đa (`test_price_slider_max_twenty_filters_products_within_budget`) | 1. Mở trang chủ (khoảng giá mặc định 1–100).<br>2. Focus thanh trượt giá tối đa và nhấn `PageDown` 4 lần để hạ về `20`. | Max price = `20` (4 bước `PageDown`) | Thuộc tính `aria-valuenow="20"`, danh sách khớp API trả về và mọi sản phẩm hiển thị có giá `≤ $20`. |
| TC-UI-05 | Bộ lọc — Danh mục | Lọc sản phẩm theo checkbox danh mục (`test_category_filter_pliers_shows_only_matching_products`) | 1. Mở trang chủ.<br>2. Tích chọn checkbox danh mục `Pliers`.<br>3. Đọc phản hồi API và danh sách hiển thị. | Category = `Pliers` | Checkbox `Pliers` được chọn, mọi sản phẩm trả về thuộc nhóm `Pliers`, có `Combination Pliers` và không có `Claw Hammer`. |
| TC-UI-06 | Chi tiết sản phẩm | Xem trang chi tiết sản phẩm (`test_product_details_show_the_selected_item`) | 1. Mở trang chủ.<br>2. Bấm vào thẻ sản phẩm `Combination Pliers`. | `Combination Pliers` | Tên sản phẩm chứa `Combination Pliers`, số lượng mặc định là `1`, đơn giá `> 0`. |
| TC-UI-07 | Giỏ hàng | Thêm số lượng 3 sản phẩm và kiểm tra toast + badge (`test_add_three_claw_hammers_updates_cart_badge`) | 1. Mở trang chủ và vào sản phẩm `Claw Hammer`.<br>2. Nhập số lượng `3`, bấm `Add to cart`. | `Claw Hammer`, qty = `3` | Toast chứa `"Product added to shopping cart"`, badge giỏ hàng hiển thị `3`. |
| TC-UI-08 | Giỏ hàng | Kiểm tra thành tiền từng dòng và tổng giỏ hàng (`test_cart_total_matches_the_selected_product_and_quantity`, `test_b4_b`) | 1. Mở sản phẩm `Combination Pliers`, lấy đơn giá.<br>2. Đặt số lượng `2`, bấm `Add to cart`, mở giỏ hàng. | `Combination Pliers`, qty = `2` | Giỏ chứa đúng sản phẩm, số lượng `2`, `line_price = unit_price × 2`, `cart_total = unit_price × 2`. |
| TC-UI-09 | Giỏ hàng | Quay về trang chủ bằng nút Continue Shopping (`test_b1_6_cart_continue_shopping_returns_to_home`) | 1. Thêm `Claw Hammer` vào giỏ và mở giỏ hàng.<br>2. Bấm nút `Continue Shopping`. | `Claw Hammer`, qty = `1` | Điều hướng về trang chủ (`/` hoặc `/#/`), lưới sản phẩm hiển thị lại. |
| TC-UI-10 | Giỏ hàng — Toast | Kiểm tra nội dung toast chính xác khi thêm vào giỏ (`test_b4_a_add_to_cart_shows_a_toast`) | 1. Mở sản phẩm `Combination Pliers`.<br>2. Bấm `Add to cart`. | `Combination Pliers`, qty = `1` | Toast hiển thị chính xác `"Product added to shopping cart."` *(bắt được BUG-001 trên BUGGY)*. |
| TC-UI-11 | Xác thực — Đăng nhập | Đăng nhập với email không tồn tại (`test_login_with_nonexistent_email_shows_error`) | 1. Mở `/auth/login`.<br>2. Nhập email chưa đăng ký và mật khẩu sai, bấm Login. | `nobody-here@example.com`, `Wrong-Password-123` | Hiện thông báo `"Invalid email or password"`, URL vẫn ở `/auth/login`. |
| TC-UI-12 | Xác thực — Validation | Gửi form đăng nhập để trống (`test_empty_login_form_shows_both_required_field_errors`, `test_b4_d`) | 1. Mở `/auth/login`.<br>2. Để trống email và mật khẩu, bấm Login. | Trống | Ở lại `/auth/login`, hiện đủ 2 lỗi `"Email is required"` và `"Password is required"` *(bắt BUG-005)*. |
| TC-UI-13 | Tài khoản & Storage State | Tái sử dụng phiên đăng nhập đã lưu từ fixture `auth_state` (`test_saved_session_opens_the_users_account`) | 1. Fixture `auth_state` đăng nhập 1 lần ở scope `session`.<br>2. Mở `/account` bằng `logged_in_page` (context mới nạp `storage_state`). | Tài khoản `test_user` (`QA Bot`) | Mở thẳng trang tài khoản, tiêu đề `"My account"`, menu hiển thị `"QA Bot"` và mục Profile hiển thị. |
| TC-UI-14 | Liên hệ — Validation | Gửi form Contact để trống (`test_empty_contact_form_requires_subject_and_message`) | 1. Mở `/contact`.<br>2. Bấm Send khi chưa nhập dữ liệu. | Trống | Hiện thông báo lỗi `"Subject is required"` và `"Message is required"`. |
| TC-UI-15 | Liên hệ — Validation | Gửi form Contact thiếu trường Subject (`test_contact_without_subject_shows_error`) | 1. Mở `/contact`.<br>2. Điền họ tên, email, lời nhắn > 50 ký tự, không chọn Subject.<br>3. Bấm Send. | `john.doe@example.com`, message > 50 ký tự, không chọn Subject | Hiện lỗi chính xác `"Subject is required"`. |
| TC-UI-16 | Liên hệ — Validation | Từ chối email sai định dạng trên form Contact (`test_contact_form_rejects_invalid_email`) | 1. Mở `/contact`.<br>2. Nhập email không hợp lệ và bấm Send. | `invalid-email` | Hiện lỗi `"Email format is invalid"`. |
| TC-UI-17 | Liên hệ — Tải tệp lên | Từ chối tệp đính kèm có nội dung trên form Contact (`test_contact_attachment_with_content_is_rejected`) | 1. Tạo tệp `.txt` có nội dung (`"not empty"`) trong `tmp_path`.<br>2. Mở `/contact`, điền đủ thông tin hợp lệ, đính kèm tệp, bấm Send (không tạo tin nhắn rác trên site công khai). | `note.txt` (có nội dung), subject `webmaster` | Gửi bị từ chối và hiển thị đúng 1 lỗi `"File should be empty."`. |
| TC-UI-18 | Điều hướng — Tab mới | Mở liên kết GitHub ở chân trang sang tab mới (`test_footer_github_link_opens_repository_in_new_tab`) | 1. Mở trang chủ.<br>2. Bấm liên kết `GitHub` ở footer và bắt sự kiện popup. | - | Mở tab mới có URL khớp `github.com/testsmith-io/practice-software-testing` và tab gốc vẫn hiển thị trang shop. |
| TC-UI-19 | Điều hướng — Header | Kiểm tra nhãn điều hướng trên thanh Header (`test_b4_e_header_has_contact_and_search`) | 1. Mở trang chủ.<br>2. Kiểm tra text của link Contact và nút Search. | - | Link hiện `"Contact"` và nút hiện `"Search"` *(bắt BUG-002 trên BUGGY)*. |
| TC-UI-20 | Danh mục — Phân trang | Kiểm tra chuyển sang trang 2 khi có nhiều trang dữ liệu (`test_b4_f_home_lists_products`) | 1. Gọi `GET /products?page=1` kiểm tra `total > per_page`.<br>2. Mở trang chủ, lưu danh sách trang 1.<br>3. Bấm nút sang trang sau (`go_to_next_page`) và kiểm tra sản phẩm đầu tiên đổi khác. | `page=1` | Trang 2 tải danh sách sản phẩm khác trang 1 *(xanh trên cả PROD và BUGGY vì phân trang BUGGY hoạt động bình thường, chỉ khác thuộc tính `data-test`)*. |
| TC-UI-21 | Liên hệ — Tệp rỗng | Kiểm tra trình duyệt gửi tệp 0 byte (`test_contact_accepts_zero_byte_attachment_with_mocked_api`) | Điền form hợp lệ, đính kèm tệp, bấm Send. Giả lập cả request tạo tin nhắn và tải tệp. | `empty-note.txt` (0 byte) | Request multipart chứa đúng tệp rỗng và giao diện hiện lời cảm ơn. |

### 4.2. Kiểm thử API (`APIRequestContext` — `tests/buoi2/test_b2_api.py`, `test_b2_github_api.py`, `tests/buoi4/`)

| ID | Chức năng | Mô tả | Các bước thực hiện | Input data | Kết quả mong đợi |
|---|---|---|---|---|---|
| TC-API-01 | Health check | Kiểm tra API đang hoạt động (`test_b2_1_status_returns_toolshop`) | Gửi `GET /status`. | - | HTTP `200`, `app_name == "Toolshop"`. |
| TC-API-02 | Danh sách sản phẩm | Kiểm tra cấu trúc phân trang và kiểu dữ liệu JSON (`test_b2_2_products_first_page_has_pagination_and_product_shape`) | Gửi `GET /products?page=1` và duyệt từng phần tử `data`. | `page=1` | HTTP `200`; đủ khóa `current_page`, `data`, `per_page`, `total`, `last_page`; `0 < len(data) <= per_page`; `id` là `str`/`int`, `name` không rỗng, `price > 0`. |
| TC-API-03 | Tìm kiếm (Data-driven JSON) | Kiểm tra API tìm kiếm với bộ từ khóa đọc từ `data/search_keywords.json` (`test_b2_3`, `test_b4_g`) | Đọc mảng từ `data/search_keywords.json`, gửi `GET /products/search?q=<keyword>` cho từng dòng. | `pliers`, `hammer`, `saw`, `wrench` | HTTP `200`, kết quả không rỗng và mọi tên sản phẩm đều chứa từ khóa tương ứng *(bắt BUG-003 với `wrench`)*. |
| TC-API-04 | Xử lý lỗi 4xx | Kiểm tra lỗi `401` (chưa xác thực) và `404` (không tồn tại) (`test_b2_4a`) | Gửi `GET /users/me` không có header token và `GET /products/does-not-exist`. | `/users/me`, `/products/does-not-exist` | Trả về đúng mã `401` và `404`. |
| TC-API-05 | Đăng ký — Validation | Gửi body rỗng khi đăng ký (`test_b2_4b_register_empty_body_returns_422_with_field_errors`) | Gửi `POST /users/register` với `{}`. | `{}` | HTTP `422`, JSON chứa danh sách lỗi không rỗng cho `email` và `password`. |
| TC-API-06 | Đăng ký — Chính sách mật khẩu | Từ chối mật khẩu nằm trong dữ liệu rò rỉ (`test_b2_4c_register_leaked_password_is_rejected`) | Gửi `POST /users/register` với email mới và mật khẩu yếu/rò rỉ. | `Welcome01!` | HTTP `422` kèm thông báo lỗi ở trường `password`. |
| TC-API-07 | Xác thực Bearer Token | Gọi endpoint yêu cầu quyền bằng token (`test_b2_5a_users_me_with_token_returns_own_profile`) | Đăng nhập lấy `access_token` qua fixture `auth_token`, gửi `GET /users/me` kèm `Authorization: Bearer <token>`. | `test_user` + Bearer token | HTTP `200`, trường `email` trả về khớp với tài khoản đã tạo. |
| TC-API-08 | Bảo mật phản hồi | Phản hồi đăng ký không làm lộ mật khẩu (`test_b2_5b_register_response_does_not_expose_password`) | Gửi `POST /users/register` với tài khoản ngẫu nhiên hợp lệ. | Email mới + `strong_password()` | HTTP `201`, không có khóa `password` trong JSON trả về. |
| TC-API-09 | Giỏ hàng API | Tạo giỏ hàng mới và thêm sản phẩm (`test_b2_6_cart_add_product_quantity_two_is_stored`) | 1. `POST /carts` tạo giỏ.<br>2. `POST /carts/{id}` thêm sản phẩm đầu tiên với `quantity=2`.<br>3. `GET /carts/{id}` đối chiếu. | `product_id` đầu tiên, `quantity=2` | Có đúng 1 item trong `cart_items`, `quantity == 2`, đúng `product_id` *(tự động skip có kiểm soát trên BUGGY do không có `/carts`)*. |
| TC-API-10 | GitHub REST API | Kiểm tra metadata repo, lỗi 404, header rate-limit và bản phát hành mới nhất (`test_b2_13a..d`) | Gọi `GET /repos/microsoft/playwright-python`, `/users/<uuid>`, `/rate_limit`, `/releases/latest`. | `microsoft/playwright-python` | Đúng metadata (`Python`, `Apache-2.0`), user không tồn tại trả `404 Not Found`, `0 <= remaining <= limit`, `latest >= installed`. |

### 4.3. Kiểm thử Route / Mocking & Kết hợp API + UI (`tests/buoi2/test_b2_network.py`)

| ID | Chức năng | Mô tả | Các bước thực hiện | Input data | Kết quả mong đợi |
|---|---|---|---|---|---|
| TC-NET-01 | Chặn tài nguyên (`page.route`) | Chặn tải ảnh nhưng trang chủ vẫn hiển thị sản phẩm (`test_b2_7_home_without_images_still_lists_products`) | 1. Đăng ký `page.route()` hủy (`route.abort()`) các request ảnh `.png/.jpg/.webp/.avif/.svg`.<br>2. Mở trang chủ. | Regex tệp ảnh | Tên sản phẩm vẫn hiển thị và danh sách URL bị chặn không rỗng. |
| TC-NET-02 | Giả lập danh sách rỗng | Mock API trả về 0 sản phẩm (`test_b2_8_home_with_empty_product_list_shows_no_results`) | 1. Mock `/products` trả HTTP `200` với `EMPTY_PAGE` (`data: []`).<br>2. Mở trang chủ. | `EMPTY_PAGE` | Hiện `"There are no products found."` và `0` thẻ sản phẩm. |
| TC-NET-03 | Giả lập lỗi 500 | Mock API lỗi máy chủ 500 (`test_b2_9_home_when_product_api_fails_page_stays_usable`) | 1. Mock `/products` trả HTTP `500` với `{}`.<br>2. Mở trang chủ. | HTTP `500` | Không crash giao diện, `0` thẻ sản phẩm và ô tìm kiếm vẫn nhập liệu được (`to_be_editable`). |
| TC-NET-04 | Sửa đổi phản hồi API | Chặn và sửa giá sản phẩm đầu tiên thành `$999.99` (`test_b2_10_home_renders_price_from_api_response`) | 1. Gọi `route.fetch()` lấy JSON thật, sửa `data[0].price = 999.99`, trả bằng `route.fulfill()`.<br>2. Mở trang chủ. | `price = 999.99` | Giá của sản phẩm đầu tiên trên giao diện hiển thị `$999.99`. |
| TC-NET-05 | Bơm token bỏ qua form đăng nhập | Chèn `auth-token` vào storage trước khi mở `/account` (`test_b2_11_account_page_with_token_injected_skips_login_form`) | 1. Dùng `api_authenticated_page` tiêm token vào `localStorage`/`sessionStorage`.<br>2. Mở `/account`. | `auth_token` | Mở thẳng trang `My account`, menu hiển thị `QA Bot` không cần qua form đăng nhập. |
| TC-NET-06 | Tái sử dụng `storage_state` | Mở tài khoản từ trạng thái phiên đã lưu (`test_b2_12_logged_in_page_shows_user_menu`) | Mở `/account` bằng `logged_in_page`. | `auth_state` (`state.json`) | Hiển thị tiêu đề `"My account"` và tên người dùng `"QA Bot"`. |

### 4.4. Kiểm thử BDD (`pytest-bdd` — `tests/buoi3/`)

| ID | Chức năng | Mô tả | Các bước thực hiện (Gherkin) | Input data (`Examples`) | Kết quả mong đợi |
|---|---|---|---|---|---|
| TC-BDD-01 | BDD — Tìm kiếm (`search.feature`) | `Scenario Outline`: tìm kiếm trả về sản phẩm khớp từ khóa | `Given` ở trang chủ → `When` tìm `<keyword>` → `Then` caption chứa `<keyword>` và mọi tên sản phẩm chứa `<keyword>`. | `pliers`, `hammer`, `saw` (3 ca) | Cả 3 ca sinh từ bảng `Examples` đều pass, gọi lại `HomePage`. |
| TC-BDD-02 | BDD — Tìm kiếm rỗng (`search.feature`) | `Scenario`: tìm kiếm từ khóa không tồn tại | `Given` ở trang chủ → `When` tìm `"zzz-no-such-tool"` → `Then` thấy `"There are no products found."`. | `zzz-no-such-tool` | Hiện đúng thông báo không tìm thấy và `0` sản phẩm. |
| TC-BDD-03 | BDD — Giỏ hàng (`cart.feature`) | `Scenario Outline`: mở sản phẩm, thêm số lượng vào giỏ và kiểm tra tiền | `Given` ở trang chủ → `When` mở `<product>`, thêm `<quantity>`, mở giỏ → `Then` kiểm tra tên, thành tiền và tổng giỏ. | `Combination Pliers` (1), `Claw Hammer` (3) | Cả 2 ca pass; `line_price = unit_price × quantity`, `total = sum(line_prices)`, gọi lại `HomePage`, `ProductPage`, `CartPage`. |

---

## 5. CI/CD (GitHub Actions), Báo cáo & Trace Viewer

### 5.1. Giải thích cấu hình CI (`.github/workflows/ci.yml`)

| Cấu hình | Lý do lựa chọn |
|---|---|
| Trigger `push` (`main`), `pull_request`, `workflow_dispatch` | Chạy sau khi merge vào `main`, kiểm tra mọi PR trước khi gộp và hỗ trợ kích hoạt thủ công khi cần |
| `fail-fast: false` | Giữ cả 3 job trình duyệt chạy hết để so sánh lỗi và thu đủ bằng chứng nếu 1 trình duyệt bị đỏ |
| Ma trận `chromium`, `firefox`, `webkit` trên `ubuntu-latest` | Kiểm chứng toàn bộ suite PROD trên cả 3 engine trình duyệt |
| `-n 2` (`pytest-xdist`) | Giới hạn số tiến trình song song phù hợp tài nguyên runner GitHub (2 nhân CPU) và container Docker Toolshop; trên máy cá nhân dùng `-n 4` (tránh `-n auto` gây timeout trên site công khai) |
| `--reruns 1` (`pytest-rerunfailures`) | Tự chạy lại tối đa 1 lần trong CI khi gặp lỗi tạm thời, tránh che giấu lỗi thật bằng số lần retry quá lớn |
| `--html=report.html --self-contained-html` | Tạo báo cáo HTML độc lập dễ tải về xem ngay |
| `--tracing retain-on-failure --screenshot only-on-failure` | Lưu trace và ảnh chụp khi có test fail để gỡ lỗi nhanh qua Trace Viewer mà không làm phình dung lượng artifact |
| `if: always()`, tên riêng từng trình duyệt, `retention-days: 7` | Luôn upload `report-chromium`, `report-firefox`, `report-webkit`, `report-buggy` ngay cả khi job fail và tự dọn sau 7 ngày |
| Toolshop tự dựng bằng Docker (`toolshop/`) | Tránh Cloudflare của site công khai chặn trình duyệt chạy từ máy chủ GitHub, đồng thời mỗi job có dữ liệu sạch riêng |
| Job `buggy` với `SPRINT: sprint5-with-bugs`, `ROUTE_PREFIX: /#`, `CART_API_AVAILABLE: 'false'`, `continue-on-error: true` | Chạy nguyên bộ test (không sửa assertion) trên bản BUGGY để thu bằng chứng lỗi mà không làm đỏ trạng thái CI của nhánh `main` |

### 5.2. Bằng chứng CI và Trace Viewer

- **Bản nộp:** [CI của nhánh main](https://github.com/hoanglean/toolshop-practice--HoangLeAn-NguyenQuocDat/actions/workflows/ci.yml?query=branch%3Amain) hiển thị lượt chạy theo từng commit. Xem [hồ sơ kiểm chứng](docs/FINAL_VERIFICATION.md) để đọc kết quả PROD và BUGGY.

- **Lượt CI xanh trên 3 trình duyệt:** [GitHub Actions run 44979742754](https://github.com/hoanglean/toolshop-practice/actions/runs/44979742754) có đủ 3 artifact báo cáo (`report-chromium`, `report-firefox`, `report-webkit`).

![Ba job CI thành công](docs/evidence/buoi-3-ci-green.png)

- **Kiểm chứng Trace Viewer khi có test lỗi:** [Lượt CI cố ý sai assertion (run 44979947896)](https://github.com/hoanglean/toolshop-practice/actions/runs/44979947896) đổi tạm kỳ vọng tiêu đề tìm kiếm thành `plierz` trong `tests/ui/test_smoke.py`. Mỗi job báo 1 failed, 3 passed và 1 rerun; ảnh dưới mở trực tiếp từ `trace.zip` trong artifact `report-chromium` cho thấy trang hiển thị `Searched for: pliers` nhưng test kỳ vọng `plierz`. Bản sửa ngay sau đó khôi phục kỳ vọng về `pliers`.

![Trace Chromium hiển thị kỳ vọng plierz và nội dung pliers](docs/evidence/buoi-3-trace-viewer.png)

- **Kiểm chứng Branch Protection:** Khi CI đỏ, GitHub trả `mergeable_state=blocked`. Nhánh `main` yêu cầu Pull Request, ít nhất 1 approval và đủ 3 status check `test (chromium)`, `test (firefox)`, `test (webkit)` (áp dụng cả quản trị viên).
- **Lượt CI kiểm chứng Regression trên BUGGY:** [GitHub Actions run 46410392706](https://github.com/hoanglean/toolshop-practice/actions/runs/46410392706/job/141819482495) (chi tiết 6 lỗi thật và phân loại khác biệt môi trường — gồm nút phân trang — xem tại [docs/BUG_REPORT.md](docs/BUG_REPORT.md)).

---

## 6. Công bố sử dụng AI (theo Mục 6 yêu cầu đồ án)

Nhóm có sử dụng công cụ AI hỗ trợ trong một số hạng mục dưới đây. Mọi đoạn code và tài liệu có AI hỗ trợ đều được thành viên kiểm tra lại, tự chạy kiểm chứng thực tế trên cả môi trường PROD và BUGGY, và thành viên đứng tên commit hiểu rõ từng dòng code cũng như lý do chọn locator.

| Hạng mục / Tệp liên quan | Công cụ AI | Nội dung AI hỗ trợ | Vấn đề phát hiện & cách nhóm hiệu chỉnh / kiểm chứng | Commit |
|---|---|---|---|---|
| `tests/buoi4/test_b4_ai_contact.py` (`test_contact_without_subject_shows_error`) | Chatbot / AI Agent | Sinh bản nháp kiểm tra form Contact thiếu trường Subject, ban đầu dùng `expect(contact.subject_error).to_be_visible()` | Assertion ban đầu quá lỏng (chỉ kiểm tra hiển thị, không kiểm tra nội dung thông báo). Thành viên sửa thành `expect(contact.subject_error).to_have_text("Subject is required")` để siết chặt kỳ vọng | `6c4ff00` (draft), `91c7138` (fix) |
| `tests/ui/test_regression.py`, `pages/base_page.py`, `pages/home_page.py` | AI Agent | Hỗ trợ viết 4 ca UI mục 3.2 (thanh trượt giá tối đa, lọc danh mục `Pliers`, tải tệp lên ở form Contact, mở tab mới link GitHub footer) cùng các helper tương ứng (`lower_max_price`, `filter_by_category`, `open_footer_github`, `go_to_next_page`) | Bản đầu của test tải tệp gửi form thành công lên site công khai; sau khi rà soát theo quy định đã đổi sang từ chối tệp có nội dung (`File should be empty.`), bổ sung fallback locator phân trang `.pagination-next a` và chạy kiểm chứng trên cả PROD lẫn BUGGY | `dfde505`, nhánh `sprint-5-ui-scenarios` |
| `.github/workflows/ci.yml`, `conftest.py`, `docs/BUG_REPORT.md`, `tests/buoi4/` | AI Agent | Hỗ trợ rà soát cấu hình CI, cập nhật fixture tương thích môi trường BUGGY (`ROUTE_PREFIX`, `sessionStorage`, `CART_API_AVAILABLE`), bổ sung test thử thách B4.6 và đối chiếu báo cáo lỗi với đáp án lớp | Thành viên đối chiếu trực tiếp với log CI và kết quả chạy PROD/BUGGY, tách phân trang (`BUG-007` cũ) ra khỏi danh sách lỗi thật vì chỉ khác `data-test`, giữ 6 lỗi thật có bằng chứng (`docs/screenshots/BUG-002..006.png`) | `4c71f2f`, `5221c22`, nhánh `sprint-5-ui-scenarios` |
| `README.md` | AI Agent | Hỗ trợ rà soát đối chiếu yêu cầu đồ án cuối kỳ và chuẩn hóa trình bày Mục 4 (bảng test case tổng hợp, hướng dẫn chạy) & Mục 6 (công bố sử dụng AI) | Thành viên đối chiếu lại từng test case, lệnh chạy (`-n 4`), đường dẫn tệp và lịch sử commit thực tế trong repo | `2b141ab`, nhánh `sprint-5-ui-scenarios` |
| `conftest.py`, test giỏ hàng, test Contact và hồ sơ nghiệm thu | AI Agent | Hỗ trợ tái sử dụng tài khoản test cho giỏ hàng, giả lập API Contact và kiểm tra request multipart 0 byte | Test gửi form sử dụng phản hồi giả lập cho cả tạo tin nhắn và tải tệp. CI chạy cùng bộ test trên PROD và BUGGY. | Nhánh `final-project-verification` |

---

## 7. Ghi chú kiểm chứng kỹ thuật bổ sung (Buổi 3 & Buổi 4)

### 7.1. Kết quả BDD (`tests/buoi3`)

Chạy `python -m pytest tests/buoi3 -v` đạt **6 passed** (3 dòng `Examples` + 1 `Scenario` của `search.feature`; 2 dòng `Examples` của `cart.feature`: `Combination Pliers / 1` và `Claw Hammer / 3`). Các step dùng lại Page Object, truyền đối tượng qua `target_fixture` (`home`, `product_page`, `unit_price`, `cart`) và dùng `{quantity:d}` để tính đơn giá nhân số lượng.

### 7.2. Đọc Trace Viewer cho bài sắp xếp giá (`test_b1_7_sort_by_price_orders_products`)

Chạy `pytest tests/buoi1 -k b1_7 --tracing on` trên public PROD đạt 2 passed. Kết quả phân tích từ trace Chromium của ca `price,asc`:
1. Khi chọn sắp xếp, trình duyệt gửi `QUERY /products` tới API Toolshop với body JSON `{"page":"0","sort":"price,asc","between":"price,1,100","is_rental":"false"}`.
2. Bước tốn thời gian nhất là chờ phản hồi danh sách sản phẩm ban đầu khi mở trang chủ (~2,34 giây); bước đợi dấu mốc sắp xếp sau khi chọn sort mất ~0,91 giây.
3. Khi test đọc danh sách giá, phần tử `sorting_completed` đã hiển thị, đảm bảo đồng bộ hoàn tất trước khi thực hiện assertion.
