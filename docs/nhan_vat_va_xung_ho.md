# Danh sách Nhân vật, Kiểu Xưng hô & Cách Gọi nhau (*Love Yuri* & *More☆Love Yuri*)

> Tài liệu tổng hợp trực tiếp từ lời thoại gốc tiếng Trung (`# ...`) trong [LoveYuriscript.rpy](../Love%20yuri/LoveYuriscript.rpy) (Phần 1) và [MoreLoveYuriscript.rpy](../More%20Love%20Yuri/MoreLoveYuriscript.rpy) (Phần 2).

---

## 1. Bảng tổng quan nhân vật & nhãn thoại

### 1.1. Nhân vật chính & tuyến cố định

| Tên tiếng Trung | Mã speaker (P1 → P2) | Bút danh / Nghệ danh / Chức danh | Vai trò trong series | Số câu thoại (theo gốc CN) |
|---|---|---|---|---|
| **舒谕** (Thư Dụ / Shūyù) | `shuyu` → `ShuYu` (+ `shuyu_s`/`ShuYu_s`, `kongbai_s`/`KongBai_s`, `<narrator>`) | **舍言** (Xá Ngôn — ghép từ nửa trái của 2 chữ 舒 + 谕), thường được gọi **舍言老师** | Nhân vật chính (người kể ngôi thứ nhất), chị kế của Lộc Khê, tác giả tiểu thuyết mạng *《双生》* (Song Sinh) | P1: 551 + 1 `_s` + 31 `kongbai_s` + 794 `<narrator>`<br>P2: 617 + 6 `_s` + 33 `KongBai_s` + 685 `<narrator>` |
| **鹿溪** (Lộc Khê / Lùxī) | `luxi` → `LuXi` (+ `LuXi_s`, P1 có `shiyinwenjian`) | **魔法少女小爱** (Ma Pháp Thiếu Nữ Tiểu Ái), gọi tắt **小爱** / **爱酱** / **小爱老师** | Nhân vật chính thứ hai, em gái kế (sau thành người yêu & bạn đời) của Thư Dụ, diễn viên lồng tiếng (CV) | P1: 380 (+ 2 `shiyinwenjian`)<br>P2: 535 (+ 3 `LuXi_s`) |
| **饼** / **饼干** (họ Bính / Bính Can) | `zebian` → `BingGan` | **饼责编** / **饼姐** / **饼干姐** | Biên tập viên phụ trách (责编) của Thư Dụ tại nền tảng tiểu thuyết, đồng thời điều phối các dự án chuyển thể *《双生》* | P1: 163<br>P2: 94 |
| **叶岚** (Diệp Lam / Yèlán) | *(Không có ở P1)* → `YeLan` (ban đầu ẩn tên là `WenHao`) | **叶岚老师** / **叶岚前辈** | Diễn viên lồng tiếng nổi tiếng (từng lồng tiếng vai chị trong *《双生》*), đàn chị trong nghề của Lộc Khê, cuối P2 làm chủ hôn | P1: 0<br>P2: 43 (+ 5 câu dưới nhãn `WenHao`) |

> **Lưu ý về chữ Hán tên nhân vật chính:** Tên thật trong kịch bản gốc của nhân vật chính là **舒谕** (Thư Dụ — âm Hán Việt là *Thư Dụ*, không phải *Thư Dự* `舒予`), dựa theo câu thoại giải thích nguồn gốc bút danh của Lộc Khê ở Phần 1: *“‘舒谕’各自的左半边就是‘舍言’吧？”* (nửa trái của `舒` là `舍`, nửa trái của `谕` là `言`).

> **Lưu ý kỹ thuật ở Phần 1:** Có 86 block trong `LoveYuriscript.rpy` mà dòng tiếng Trung gốc có nhãn `shuyu`/`zebian`/`luxi`, nhưng dòng tiếng Anh active bên dưới bị lược bỏ tên speaker (hiển thị dạng tự sự/NVL). Khi dịch cần căn cứ vào **nhãn ở dòng comment tiếng Trung** để xác định đúng người nói.

---

### 1.2. Nhãn phụ, nhân vật quần chúng & nhân vật chỉ được nhắc tên

| Mã speaker / Tên | Xuất hiện | Vai trò & ngữ cảnh | Số dòng |
|---|---|---|---|
| `WenHao` (`???`) | Phần 2 | Nhãn ẩn danh dùng cho **2 người khác nhau** trước khi lộ danh tính:<br>1) **Nữ đạo diễn lồng tiếng** ở phòng thu (L4481–4693) — người từng làm ở phần 1, biết tên thật của Lộc Khê và giới thiệu vai cho cô.<br>2) **Diệp Lam** (L7339–7433) — trước khi tháo kính râm và tự giới thiệu tên ở L7441. | 14 (9 của Đạo diễn + 5 của Diệp Lam) |
| `STAFF` | Phần 2 | Nhân viên/ekip tổ chức sự kiện và buổi livestream quảng bá *《双生》* mùa 2. | 13 |
| `FenSi_s` / `FenSi` | Phần 2 | Nữ fan hâm mộ tại buổi ký tặng 2 năm *《双生》* (xin Thư Dụ vẽ hình chibi). | 2 (1 + 1) |
| `ZhuChiRen` | Phần 2 | MC dẫn chương trình buổi livestream quảng bá *《双生》* mùa 2. | 1 |
| `GongZuoRenYuan` | Phần 2 | Nhân viên phòng thu gọi tên Diệp Lam ngoài hành lang. | 1 |
| `JingCha_s` | Phần 2 | Cảnh sát gọi điện báo cho Thư Dụ đã bắt được nghi phạm (là người vị thành niên). | 1 |
| `LiangRen` | Phần 2 | Cả hai nhân vật chính (Thư Dụ & Lộc Khê) đồng thanh nói *"我愿意"* (Tôi đồng ý) tại lễ cưới. | 1 |
| **刘老师** (Lưu lão sư) | Phần 1 (nhắc tên & có mặt trong cảnh phòng thu) | Nữ đạo diễn lồng tiếng / thu âm kịch truyền thanh *《双生》* (được gọi là `配音导演刘老师`). | 0 (không có nhãn thoại riêng) |
| **Mẹ Thư Dụ & Bố Lộc Khê** | P1 & P2 (chỉ nhắc đến) | Mẹ của Thư Dụ và bố của Lộc Khê tái hôn ở đầu P1 rồi đi hưởng tuần trăng mật ở Maldives, để hai chị em ở nhà; cuối P2 có mặt chúc phúc ở đám cưới. | 0 |

---

## 2. Hồ sơ phong cách nói chuyện (Chủ ngữ – Vị ngữ) từng nhân vật

### 2.1. Thư Dụ (`shuyu` / `ShuYu`)
- **Tự xưng (chủ ngữ):**
  - Luôn tự xưng **我** (*tôi / chị / em / mình*).
  - Đôi khi tự xưng **姐姐我** (kiểu trêu đùa nhận vai chị trước mặt Lộc Khê, ví dụ P2 L8123: *“我都不知道，你跟姐姐我都有小秘密了。”*).
  - Khi giới thiệu trong công việc dùng tên/bút danh: **我是舍言** (P1 L6536, L10486).
- **Cách đặt câu & ngữ khí:**
  - **Trong độc thoại nội tâm (`<narrator>`, `kongbai_s`):** Hay tự giễu, phản ứng nhanh kiểu "tsukkomi" (bắt bẻ ngầm trong đầu), câu văn giàu miêu tả cảm xúc và nhiều dấu gạch ngang `——` hoặc dấu `……` ngập ngừng.
  - **Khi nói chuyện:** Mềm mỏng, hơi thiếu tự tin trước người lạ/nơi đông người (tự nhận là người hướng nội/sợ xã hội — 社恐), dễ luống cuống khi bị hỏi dồn (*“啊？哎？”*, *“那个……”*, *“抱、抱歉”*).
  - **Với Lộc Khê:** Ban đầu cố giữ kẽ làm chị tốt nhưng hay lúng túng; sau khi thân và yêu nhau thì nói chuyện tự nhiên, hay cưng chiều, trêu ngược lại Lộc Khê và sẵn sàng bảo vệ em hết mình khi gặp chuyện.

### 2.2. Lộc Khê (`luxi` / `LuXi`)
- **Tự xưng (chủ ngữ):**
  - Thường tự xưng **我** (*em / tôi / mình*).
  - Khi dùng vai trò diễn viên lồng tiếng giao lưu fan/livestream thì xưng tên nghề nghiệp: **我是——魔法少女小爱** (P2 L3589, L3691).
- **Cách đặt câu & ngữ khí:**
  - **Giai đoạn đầu Phần 1:** Ít nói, câu ngắn, kín kẽ, hay mở đầu bằng `……` (*“嗯。”*, *“……我吃饱了。”*).
  - **Sau khi thân & trong Phần 2:** Hoạt bát, thẳng thắn, có chút tinh nghịch kiểu "mèo nhỏ" nhưng đôi lúc rất sắc sảo và lý trí. Hay dùng trợ từ cuối câu nhẹ nhàng (`啦`, `哦`, `嘛`, `~`) khi làm nũng hoặc trêu Thư Dụ, và chuyển sang giọng cứng rắn, rành mạch khi bảo vệ nguyên tắc nghề nghiệp (như khi từ chối để chị "chạy chọt" ở P1 L9280).
  - **Trong công việc (trước fan / tiền bối / BTV):** Lễ phép, chuyên nghiệp, giữ nụ cười tràn đầy năng lượng (*元气*).

### 2.3. Bính Tỷ / Biên tập viên (`zebian` / `BingGan`)
- **Tự xưng (chủ ngữ):**
  - Tự xưng **我** (*tôi / chị*), khi tự giới thiệu công việc nói **我是饼责编** (P1 L6542).
- **Cách đặt câu & ngữ khí:**
  - Chuyên nghiệp, thực tế, thẳng thắn, nhiều lúc bất lực ("ôm trán thở dài") trước độ lầy và trí nhớ kém của Thư Dụ (*“……你到底什么时候才能记住我不姓陈啊！”*, *“……我就当作是这么回事吧，舍言老师。”*).
  - Khi thúc tiến độ hoặc nhắc nhở quy định kiểm duyệt thì dứt khoát, rành mạch; ngoài giờ hoặc sang Phần 2 khi đã quá quen thì hay cà khịa, trêu chọc cả Thư Dụ lẫn Lộc Khê (*“你也不想变成整天无所事事在家吃软饭的无业游民吧！”*, *“你礼貌吗？”*).

### 2.4. Diệp Lam (`YeLan`)
- **Tự xưng (chủ ngữ):**
  - Tự xưng **我** (*tôi*), giới thiệu là **我叫叶岚，是一名配音演员** (P2 L7505).
- **Cách đặt câu & ngữ khí:**
  - Phong thái phóng khoáng, tự tin, điềm tĩnh và hơi "tinh quái" (hay cười nhẹ kiểu *笑呵呵* / *云淡风轻*, nói câu gây bất ngờ rồi bình thản bỏ đi, như việc thản nhiên công khai mình cũng thích con gái ngay lần đầu gặp Thư Dụ).
  - Lịch sự nhưng không quá câu nệ: ban đầu dùng **您** vì phép lịch sự trong ngành, nhưng câu chữ vẫn thoải mái, thân thiện, thỉnh thoảng dùng `啊哈哈`, `呀`, `咯`, `啦`.

---

## 3. Ma trận cách gọi nhau & xưng hô giữa các cặp nhân vật

### 3.1. Thư Dụ ↔ Lộc Khê (Biến chuyển qua 3 giai đoạn)

Đây là cặp có cách xưng hô biến đổi rõ rệt nhất theo tiến trình tình cảm và hoàn cảnh giao tiếp (riêng tư vs công khai):

| Giai đoạn / Ngữ cảnh | Thư Dụ gọi Lộc Khê | Lộc Khê gọi Thư Dụ | Ghi chú ngữ cảnh thực tế trong script |
|---|---|---|---|
| **1. Đầu Phần 1 (mới thành chị em kế, chưa biết nghề của nhau)** | Gọi **你** (bạn/em), gọi tên **鹿溪** trong suy nghĩ | Gọi **你** (chị), gọi là **姐姐** trong file thu âm thử vai (`shiyinwenjian`: *“……姐姐，我已经不是小孩子了……”*) | Hai người giữ khoảng cách, nói chuyện ít, lúng túng. |
| **2. Giữa Phần 1 (lộ danh tính tác giả – seiyuu, tập diễn chung)** | Ban đầu gọi trêu là **“魔法少女小爱”** hoặc **鹿溪女士**, gọi **你**; lúc thân hơn gọi **鹿溪**, **妹妹**, **乖妹妹** | Lúc trêu hoặc nói về công việc gọi **舍言老师** + **你**; từ L3562 trở đi khi tập thoại và ở nhà chính thức chuyển sang gọi **姐姐** + **你** (chỉ gọi **小舒** / **谕** khi đang đọc nháp thoại nhân vật trong *《双生》*) | Mốc chuyển quan trọng ở P1 L3502–3562: Lộc Khê hỏi muốn gọi thế nào rồi bắt đầu gọi **姐姐** tự nhiên hơn. |
| **3. Cuối Phần 1 & Phần 2 — Ở riêng / đời thường** | Gọi **鹿溪**, **妹妹**, **你**.<br>Từ P2 L5135 trở đi (theo đề nghị của Lộc Khê), ở chỗ riêng tư gọi nhau là **宝宝** (*bé yêu / bảo bối / cưng*) | Gọi **姐姐** + **你**.<br>Đôi lúc trêu chọc hoặc nhắc chuyện viết lách thì gọi đùa là **舍言老师** / **我们的舍言老师** | P2 L5135–5207: Lộc Khê bảo *“叫我宝宝吧”* và nhấn mạnh đây là cách gọi **chỉ dùng riêng tư** (*“‘宝宝’这种称呼，当然是私底下叫的……”*). |
| **4. Phần 2 — Nơi công cộng / Phòng thu / Ký tặng / Livestream** | Phải kiềm lại, gọi **小爱** hoặc **小爱老师** (hay lỡ miệng nói *“我跟鹿溪……我是说小爱老师”* rồi bị Lộc Khê lườm) | Gọi **舍言老师** (thỉnh thoảng lỡ miệng gọi *“姐……咳……舍言老师”* hoặc *“姐姐……我……我和舍言老师”*) | Vì giữ bí mật quan hệ riêng tư & giữ hình tượng chuyên nghiệp trước đối tác, fan, nhân viên. |

> **Gợi ý dịch tiếng Việt cho cặp Thư Dụ – Lộc Khê:**
> - **Giai đoạn đầu P1:** Thư Dụ xưng **tôi** – gọi **em / cô bé** (hoặc **chị** – **em** gượng gạo ở thoại trực tiếp vì vừa nhận làm chị em); Lộc Khê xưng **tôi / em** – gọi **chị** (ít mở miệng, cộc/lịch sự).
> - **Từ giữa P1 trở đi & P2 (riêng tư):** Thống nhất cặp **chị – em** (`姐姐` / `妹妹`).
> - **Khi đóng vai công việc / nơi công cộng:** Chuyển sang **tác giả Xá Ngôn / cô Xá Ngôn / thầy Xá Ngôn** ↔ **Tiểu Ái / cô Tiểu Ái** (hoặc **anh/chị – tôi** kiểu đồng nghiệp lịch sự tùy quy chuẩn kính ngữ `老师` mà team chốt).
> - **Từ *宝宝* (P2 L5135+):** Nên chọn một từ gọi thân mật vừa ngọt vừa không quá sến/lố so với ngữ khí ngại ngùng của Thư Dụ (ví dụ: **bé yêu**, **bảo bối**, **cưng** hoặc giữ **em yêu / bé con**).

---

### 3.2. Thư Dụ ↔ Biên tập viên Bính (`zebian` / `BingGan`)

| Giai đoạn | Bính Tỷ gọi Thư Dụ | Thư Dụ gọi Bính Tỷ | Ghi chú chi tiết |
|---|---|---|---|
| **Phần 1 — Qua tin nhắn / điện thoại trước khi gặp mặt** | Dùng kính ngữ **您** (ngài/chị/thầy), gọi **舍言老师** hoặc **老师** | Dùng **你** (trong suy nghĩ/tin nhắn gọi là **责编** / **编辑小姐姐**) | BTV rất lịch sự dù đang giục sửa cảnh "nóng" trong bản thảo. |
| **Phần 1 — Lúc gặp mặt ở phòng thu → về sau** | Mở đầu nói **您好，我是饼责编**, vẫn giữ **舍言老师** + **您** khi trao đổi công việc, xen **你** lúc than phiền chuyện quên tên | Lúc chào lần đầu rất kính cẩn: **您好，您就是彬责编对吧？我是舍言**; sau khi làm quen gọi là **饼姐** + **你** | Running gag: Thư Dụ gọi nhầm họ Bính thành **陈姐**, **刘姐**, **张姓编辑**, **彬姐** (P1), thậm chí **冰姐** (P2 L816). |
| **Phần 2 — Khi đã hợp tác lâu năm** | Chủ yếu dùng **你** + **舍言老师** / **老师** (nói chuyện thân mật, hay trêu chọc, càu nhàu); chỉ chuyển sang **您** khi châm biếm nhẹ hoặc cảnh báo nghiêm túc (L12419, L12833) | Gọi **饼姐** (đôi khi gọi **饼干姐** trong lời dẫn), xưng **我** – gọi **你** | Thư Dụ có thể gọi thẳng, trêu đùa; quan hệ như chị em đồng nghiệp thân thiết. |

---

### 3.3. Bính Tỷ ↔ Lộc Khê

- **Bính Tỷ gọi Lộc Khê:**
  - Gọi **小爱** + **你** (P1 tại phòng thu: *“今天这么顺利啊，小爱”*, *“对于小爱你来说是个很好的机会吧”*).
  - Trong ngữ cảnh công việc ở Phần 2 khi nói trước mặt người khác hoặc nhắc tới vai trò nghệ sĩ: gọi **小爱老师** (P2 L1138: *“你和鹿溪……我是说小爱老师的互动……”*).
- **Lộc Khê gọi Bính Tỷ:**
  - Ban đầu gọi **饼责编** (P1 L6746), ngay sau đó chuyển sang gọi **饼姐** (P1 L6848) hoặc **饼干姐** (P2 L2696, L5825) + **你**.

---

### 3.4. Diệp Lam (`YeLan`) ↔ Thư Dụ & Lộc Khê (Phần 2)

| Đối tượng giao tiếp | Diệp Lam gọi đối phương | Đối phương gọi Diệp Lam | Ghi chú |
|---|---|---|---|
| **Diệp Lam ↔ Thư Dụ (lần đầu gặp ở phòng chờ, L7367–7783)** | Dùng kính ngữ **您**, gọi **舍言老师** / **老师** | Lúc đầu hỏi **请问你是……？**, sau dùng **您** đáp lại lịch sự (*“我当然知道您”*) | Diệp Lam tôn trọng vai trò tác giả nguyên tác, giữ thái độ nhã nhặn nhưng rất tự nhiên. |
| **Diệp Lam ↔ Thư Dụ (khi thân hơn ở hậu trường & lễ cưới)** | Vẫn gọi **舍言老师**, xưng hô với cặp đôi là **你们二位** / **二位** / **你们**, hoặc dùng **你** tự nhiên | Gọi **你**, nói nhắc về cô với Lộc Khê thì gọi là **叶岚女士** hoặc **叶岚** | Quan hệ ngang hàng, cởi mở (cùng cảnh ngộ yêu nữ giới, hiểu ý nhau nhanh). |
| **Diệp Lam ↔ Lộc Khê** | Gọi **小爱** (coi là *“十分喜欢的后辈”* — hậu bối rất quý mến) | Luôn gọi kính trọng là **叶岚前辈** (tiền bối Diệp Lam) | Trước đó ở P2 L4685, Lộc Khê cũng gọi nữ đạo diễn lồng tiếng (`WenHao`) là **老师**. |

---

### 3.5. Các cặp giao tiếp phụ khác

- **Đạo diễn lồng tiếng (Phần 2 `WenHao` L4481–4693) ↔ Thư Dụ & Lộc Khê:**
  - Đạo diễn gọi Thư Dụ là **舍言老师** + **你**; gọi Lộc Khê bằng tên thật (khi nói riêng) hoặc **你** thân mật (*“呵呵，不用~角色是你自己凭本事试上的嘛”*).
  - Lộc Khê gọi đạo diễn là **老师** (*“谢谢老师~”*).
  - Thư Dụ lỡ miệng nói *“我们家鹿溪……我是说小爱提起你”*.
- **STAFF / MC (`ZhuChiRen`) / Fan (`FenSi_s`) ↔ Nhân vật chính (Phần 2):**
  - Đều gọi tôn trọng bằng danh xưng nghề nghiệp kèm **老师**: **舍言老师**, **小爱老师**, **叶岚老师** (riêng MC ở L9911 gọi Diệp Lam là **叶岚老师** hoặc **老师**).
  - Thư Dụ & Lộc Khê với Fan/MC/Khán giả: xưng **我** (hoặc **我们**), gọi khán giả là **大家**.
- **Cảnh sát (`JingCha_s`) ↔ Thư Dụ (Phần 2 L12649):** trao đổi lịch sự theo công vụ.

---

## 4. Điểm cần chốt trước khi bắt đầu dịch (Checklist Glossary)

Để bản dịch hai phần *Love Yuri* và *More☆Love Yuri* đồng nhất tuyệt đối, cần thống nhất 4 quy ước sau trước khi chạy dịch thô:

1. **Cách gọi tên riêng nhân vật:**
   - Giữ phiên âm Pinyin (**Shuyu**, **Luxi**, **Sheyan**, **Binggan**, **Yelan**) hay chuyển sang Hán-Việt (**Thư Dụ**, **Lộc Khê**, **Xá Ngôn**, **Bính Can**, **Diệp Lam**)?
   - *Lưu ý:* Trong game có câu chơi chữ giải thích bút danh **舍言** tách từ 2 chữ **舒谕** (P1 L1810) và mảng hài nhầm họ **饼 / 陈 / 刘 / 张 / 彬 / 冰** (P1 L6410–6554, P2 L816). Nếu dùng Hán-Việt hoặc Pinyin thì câu giải thích/chơi chữ này cần chú thích hoặc xử lý khéo để giữ ý nghĩa.
2. **Cách dịch hậu tố `老师` (`lǎoshī`):**
   - Trong giới sáng tác mạng & lồng tiếng Trung Quốc, `老师` là kính xưng nghề nghiệp phổ biến (không phải "giáo viên"). Cần chốt sẽ dịch là **tác giả Xá Ngôn / cô Xá Ngôn / chị Xá Ngôn / thầy Xá Ngôn** hay **Xá Ngôn-sensei / Xá Ngôn lão sư / cô Tiểu Ái** tùy ngữ cảnh.
3. **Phân cấp kính ngữ `您` vs `你`:**
   - Khi `zebian` (P1) và `YeLan` (P2 đầu gặp) dùng `您`, tiếng Việt nên thể hiện bằng **chị / anh / cô / tác giả** + ngữ khí trang trọng hơn một bậc so với lúc chuyển sang `你`.
4. **Tính nhất quán tên biến giữa 2 phần:**
   - Phần 1 dùng `shuyu` / `luxi` (chữ thường), Phần 2 dùng `ShuYu` / `LuXi` (viết hoa), nhưng đều là **cùng hai nhân vật** ở hai giai đoạn kế tiếp nhau.
