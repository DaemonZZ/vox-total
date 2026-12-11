import json, re
def ts(s):
    h, m, r = s.split(':'); sec, ms = r.split(','); return int(h)*3600+int(m)*60+int(sec)+int(ms)/1000
C = {}
for b in open('016_fixed.srt', encoding='utf-8').read().strip().split('\n\n'):
    L = b.split('\n'); a, e = L[1].split(' --> '); C[int(L[0])] = (ts(a), ts(e), ' '.join(L[2:]))
def mmss(t): return f'{int(t//60)}:{int(t%60):02d}'

# (part, first cue, last cue, voice summary, visual, assets)
S = [
(0,1,1,'2026: bốn nghệ sĩ Việt bị điều tra vì ma túy','"2026" cắt giấy đập vào; 4 thẻ chân dung rơi xuống, đánh số 1–4; dấu đỏ BỊ ĐIỀU TRA; bút dạ vàng quét "ma túy" (như demo)','Ảnh 4 nghệ sĩ hoặc giữ silhouette'),
(0,2,3,'Ca sĩ, diễn viên quen thuộc','Thẻ micro "CA SĨ", clapper "DIỄN VIÊN" (đập); sóng nhạc khi "nghe nhạc", cuộn phim khi "xem phim" (như demo)','—'),
(0,4,4,'Chi Dân, An Tây lĩnh án sơ thẩm VN10','Hồ sơ CHUYÊN ÁN VN10; highlight hai tên; dấu LĨNH ÁN SƠ THẨM; khoanh đỏ VN10','Ảnh Chi Dân, An Tây'),
(0,5,6,'Miu Lê, Long Nhật, Kiều Thanh đang bị điều tra','Bảng ghim 3 thẻ tên, chỉ đỏ nối; tiêu đề ĐANG BỊ ĐIỀU TRA; dòng "Vẫn chờ kết luận…" gõ ra (như demo)','Ảnh Miu Lê, Long Nhật, Kiều Thanh'),
(0,7,8,'Bình luận: có tiền có danh sao còn dại?','Headline dựng lại + khung bình luận giả lập (avatar, tên hư cấu); một bình luận được highlight, lượt thích tăng dần','—'),
(0,9,9,'Thế giới lặp lại hơn nửa thế kỷ','Zoom từ bản đồ Việt Nam ra bản đồ thế giới; dải năm chạy từ thập niên 1970 tới nay','—'),
(0,10,14,'Prince 2016, viên thuốc giảm đau là hàng giả','Thẻ ảnh Prince + dấu năm 2016; thẻ "thuốc giảm đau" lật ra dấu HÀNG GIẢ; ảnh chuyển xám dần','Ảnh Prince (Wikimedia CC)'),
(0,15,17,'Lật hồ sơ: bốn cái bẫy','Chồng hồ sơ trong nước/ngoài nước; 4 thẻ úp đánh số; thẻ 4 gắn dấu "?"','—'),
(0,18,20,'CTA đăng ký kênh','Slot nhân vật dẫn chuyện (nếu dùng) hoặc thẻ não bộ cắt giấy + nút thích/đăng ký kiểu giấy','Quyết định dùng mèo hay không'),
(1,20,21,'Câu hỏi: cá biệt hay vết dầu loang?','Thẻ câu hỏi lớn; giọt mực rơi và loang dần trên giấy','—'),
(1,22,25,'Xếp theo thời gian 2018 → 2026','Timeline ngang 2018–2026, mỗi năm một chấm tên; 2026 dồn 4 chấm','Danh sách vụ việc theo năm'),
(1,26,27,'Một vụ sẽ kể kỹ phần sau','Chấm 2018 được kẹp giấy nhớ "kể ở phần sau", không hé lộ tên','—'),
(1,28,34,'Nghịch lý: livestream xét nghiệm để chứng minh trong sạch','Khung điện thoại livestream giả lập trong bệnh viện; cán cân: càng nhiều người bị bắt ↔ người vô can càng phải chứng minh','—'),
(1,35,39,'Con số 90% không rõ nguồn','Số "90%" khổng lồ; dấu đỏ KHÔNG RÕ NGUỒN; chữ "bình thường" hiện dần kèm cảnh báo','—'),
(1,40,43,'Xướng ca vô loài; đổ cho nghề là oan','Thẻ chữ "xướng ca vô loài" trên giấy cũ; phương trình "nghệ sĩ = ma túy" bị gạch','—'),
(1,44,46,'Khoa học nói gì? VN chưa có nghiên cứu riêng','Bản đồ VN + tập hồ sơ rỗng "chưa có nghiên cứu"; mũi tên ra nước ngoài "hàng chục năm"','—'),
(1,47,49,'1.000+ nhạc sĩ ở Anh: tử vong gấp 2–3 lần','Biểu đồ cột theo độ tuổi 20–30: nghệ sĩ so với người bình thường','Nguồn nghiên cứu'),
(1,50,53,'Tổng hợp 23 nghiên cứu (2024)','Lưới 23 biểu tượng bài báo khoa học lần lượt hiện; dấu kết luận; mũi tên chỉ sang "áp lực cụ thể"','Nguồn tổng hợp 23 nghiên cứu'),
(1,54,56,'Bốn cái bẫy, bẫy đầu tiên lúc vui nhất','4 thẻ bẫy quay lại; thẻ 1 lật: BẪY 1 – CUỘC VUI','—'),
(2,57,60,'Chạy show 3–4 sân khấu một đêm','Đồng hồ quay 22:00 → 04:00; bản đồ TP.HCM nối 4 điểm diễn; pin cạn dần, não vẫn "hưng phấn"','—'),
(2,61,63,'Tiền Phong: 3 nguyên nhân','Headline dựng lại ghi nguồn Tiền Phong; 3 dòng highlight: áp lực nghề, lịch diễn dày, môi trường về đêm','Link bài Tiền Phong'),
(2,64,68,'Quản lý quán bar: mời mọc là chuyện quen','Thẻ trích dẫn gõ chữ; silhouette quầy bar ánh đèn','Link nguồn trích dẫn'),
(2,69,77,'VN10 góp tiền mua; Cát Bà chuẩn bị sẵn','Cáo trạng VN10: các hộp nhãn chữ (ketamine, thuốc lắc), chai "nước vui" dán nhãn cảnh báo; ghim Cát Bà, 3 silhouette dấu TẠM GIAM','Link cáo trạng/báo'),
(2,78,82,'Nước vui lan ra: Quảng Ngãi, Đà Nẵng','Bản đồ VN ghim Quảng Ngãi (gần 1 kg) và Đà Nẵng (6/2026, đường dây bán cho du khách)','Link 2 vụ'),
(2,83,86,'Không có góc phố tối, chỉ có tiệc, bạn, kỳ nghỉ','"Góc phố tối" bị gạch; 3 ảnh polaroid: buổi tiệc, nhóm bạn, bãi biển','B-roll Pexels/Unsplash'),
(2,87,90,'Những cái tên vô hại','Nhãn dán "thuốc vui", "thuốc chill", "thuốc sáng tạo", "thuốc giảm stress" bóc ra để lộ chữ MA TÚY','—'),
(2,91,95,'Liam Payne, Argentina 2024','Thẻ ảnh Liam Payne; bản đồ Argentina; danh sách theo công tố viên: rượu, cocaine, thuốc chống trầm cảm','Ảnh Liam Payne (Wikimedia CC)'),
(2,96,98,'Trộn chất như đạp ga và phanh','Xe minh họa cắt giấy, hai chân đạp ga/phanh; kim đồng hồ dao động loạn','—'),
(2,99,102,'Cuộc vui là cánh cửa; bẫy 2','Cánh cửa giấy mở; thẻ 2 lật: BẪY 2 – CHỈ RỦ BẠN BÈ THÔI MÀ','—'),
(3,103,105,'Án tù vì tội tổ chức sử dụng','Hai nhãn pháp lý: "sử dụng" nhỏ, "TỔ CHỨC sử dụng trái phép" lớn, highlight','—'),
(3,106,110,'Tình huống: bạn chỉ đặt homestay','Thẻ đặt phòng giả lập; biểu tượng nhóm bạn, túi "ít đồ"; chú thích "chỉ là người đặt phòng?"','—'),
(3,111,116,'Theo luật: chuẩn bị chỗ, dụng cụ, mua cho người khác','Văn bản luật dựng lại, 3 dòng tick; đường kẻ đỏ "lằn ranh", biểu tượng người bước qua','Điều luật cụ thể'),
(3,117,121,'Khung 3–7 năm; Hữu Tín, Chi Dân ~7 năm','Thang mức án 3–7 năm (từ giữa 2025); 2 thẻ tên kèm danh sách hành vi tòa xác định','Ảnh Hữu Tín'),
(3,122,129,'Miu Lê: từ phạt hành chính tới khởi tố','Timeline 3 bước: phạt hành chính → mở rộng điều tra → khởi tố, tạm giam; ghi chú "vụ án đang điều tra"','—'),
(3,130,134,'Đà Nẵng 2025: chủ quán cũng ra tòa','Sơ đồ phòng trong quán; nhóm thanh niên, người mang ma túy, chủ quán; dấu CHỨA CHẤP','Link vụ án'),
(3,135,138,'Argentina truy tố nhân viên khách sạn, phục vụ','Bản đồ thế giới nối VN ↔ Argentina; 2 thẻ silhouette "nhân viên khách sạn", "người phục vụ"','—'),
(3,139,143,'Đà Nẵng 45 ngày: 128 vụ tổ chức, gấp đôi mua bán','Biểu đồ 2 cột tỉ lệ 2:1, số 128 đếm chạy; không ghi số mua bán nếu chưa có nguồn','Nguồn số liệu Đà Nẵng'),
(3,143,155,'Bậc thang pháp lý','Cầu thang giấy 4 bậc: phạt hành chính + quản lý 1 năm → xác định nghiện, cai bắt buộc tới 24 tháng → tái sử dụng: tù 2–3 năm (99 vụ ở Đà Nẵng) → song sắt','Văn bản luật'),
(4,156,160,'Lúc cô đơn nhất là lúc vừa xuống sân khấu','Đèn sân khấu tắt dần; đồng hồ tiếng vỗ tay về 0; phòng khách sạn trống cắt giấy','—'),
(4,161,166,'Nghệ sĩ nói về hào quang và áp lực','Thẻ trích dẫn "một nam nghệ sĩ hài" (ẩn danh như kịch bản); 2 áp lực từ Tiền Phong highlight','Link nguồn'),
(4,167,174,'Chuyên gia (VOV): cô đơn kéo dài; ma túy tới lúc yếu nhất','Đường cảm xúc "lầm tưởng" vs "thực tế lâm sàng"; nhãn "ma túy" xuất hiện ở điểm thấp nhất','Link VOV'),
(4,175,181,'Trúc Phương: thử 2021, dừng, buồn rồi dùng lại','Hồ sơ lời khai; timeline 2021 tò mò → dừng → buồn chuyện tình cảm → dùng lại','Ảnh Trúc Phương (tùy chọn)'),
(4,182,187,'~1.500 ngôi sao: hát đơn nguy cơ gấp đôi','Biểu tượng 1 người vs ban nhạc, cột 2×; câu "một cây làm chẳng nên non" với 3 cây chụm','Nguồn nghiên cứu'),
(4,188,191,'Hát đơn: không ai dám nói thật','Một người đứng giữa sân khấu, vòng ekip quanh, bong bóng thoại trống','—'),
(4,192,195,'Amy Winehouse và câu lạc bộ 27','Thẻ ảnh Amy Winehouse, tên bài hát; số 27 lớn, xung quanh Hendrix, Joplin, Cobain','Ảnh 4 nghệ sĩ (Wikimedia CC)'),
(4,196,200,'Không có tuổi 27 đặc biệt','Biểu đồ nguy cơ theo tuổi: không có đỉnh ở 27, cao suốt quãng đầu sự nghiệp; số 27 bị gạch','Nguồn nghiên cứu'),
(4,201,206,'Trải nghiệm bất lợi thời thơ ấu: ≥4 → gấp ~10 lần','3 biểu tượng (bạo hành, bố mẹ ly hôn, người nghiện rượu); cột nguy cơ ~10×; chữ "để bớt đau"','Nguồn phân tích tổng hợp'),
(5,207,210,'"Thử một lần thôi" và bẫy sập','Bong bóng thoại "Thử một lần thôi không sao đâu"; bẫy giấy sập; thẻ 4 lật: BẪY 4 – THỬ MỘT LẦN','—'),
(5,210,216,'BS Trần Thị Hồng Thu: hiểu lầm thử vài lần','Thẻ trích dẫn bác sĩ; dấu HIỂU LẦM; so sánh heroin vs ma túy tổng hợp','Link nguồn'),
(5,217,221,'Hữu Tín "lần đầu", An Tây từ 2020','Hai lời khai cạnh nhau; timeline An Tây 2020 → bị bắt (4 năm)','—'),
(5,222,227,'Dopamine: điện thoại vs ma túy','Điện thoại lướt đêm; não cắt giấy với mạch tưởng thưởng; thước so sánh "hàng trăm lần" (định tính)','—'),
(5,228,230,'Não ưu tiên chất kích thích','Danh sách ưu tiên: giấc ngủ, gia đình, danh dự, sự nghiệp trượt xuống, "chất kích thích" leo lên đầu','—'),
(5,231,235,'Dung nạp: phải dùng nhiều hơn','Tai quen tiếng ồn; cột liều tăng dần để chạm cùng một vạch cảm giác','—'),
(5,235,237,'Ma túy đá: thức trắng, hoang tưởng','Lịch đánh dấu X nhiều ngày không ngủ; vòng xoáy "hoang tưởng, ảo giác"; nhãn "ngáo đá"','—'),
(5,238,242,'Long Nhật dùng từ Tết 2026','Thẻ Long Nhật + thông tin Công an TP.HCM; lịch Tết → mũi tên kéo dài; ghi chú "đang điều tra"','Ảnh Long Nhật'),
(5,243,253,'Châu Việt Cường 2018: bi kịch','Tông tối, chỉ chữ và đồ họa: đêm dùng ma túy → ảo giác → cô gái 20 tuổi tử vong → tội giết người, phúc thẩm 11 năm. Không ảnh nạn nhân, không dựng lại','Ảnh Châu Việt Cường (tùy chọn)'),
(5,254,256,'27 vụ án do loạn thần vì ma túy đá (10 tháng 2025)','Lưới 27 chấm đỏ hiện dần trên bản đồ VN','Nguồn số liệu'),
(5,257,261,'Prince và ly nước vui: cùng một bẫy','Chia đôi màn hình: viên thuốc của Prince / ly "nước vui"; silhouette người bình thường bước vào','—'),
(6,262,268,'Cái giá: sự nghiệp','Trang nghệ sĩ giả lập: thẻ Miu Lê bị gỡ; chương trình rút khỏi nền tảng; trích lời An Tây tại tòa','—'),
(6,269,272,'Gia đình giấu vì sĩ diện','Biểu tượng ngôi nhà; headline SGGP dựng lại','Link SGGP'),
(6,273,277,'Nên và không nên khi người thân dính vào','Hai cột: ✕ la rầy sai cách, khuyên suông | ✓ nói chuyện lúc tỉnh táo, hỏi để kể, cùng đi gặp bác sĩ','—'),
(6,278,282,'Từ 12/2025: kỳ thị bị phạt tới 2 triệu','Tờ tiền 2 triệu + dấu phạt; người bị đẩy xa khó quay lại','Văn bản quy định'),
(6,283,287,'Hỗ trợ cai tự nguyện, cai tại gia đình, cộng đồng','3 biểu tượng: nhà, cộng đồng, cơ sở; cánh cửa mở "con đường quay lại"','Điều luật'),
(7,288,290,'Không phải dù có tất cả, mà chính vì','Quay lại khung bình luận ở cảnh 5; chữ "DÙ" bị gạch, thay bằng "CHÍNH VÌ"','—'),
(7,291,294,'Tóm tắt bốn cái bẫy','4 thẻ bẫy xếp hàng; thẻ 4 sáng lên "không chỉ người nổi tiếng"','—'),
(7,295,301,'Chê trách dễ, hiểu mới khó; người tiếp theo','Silhouette người nổi tiếng chuyển thành bạn, em, con','—'),
(7,302,307,'Hỏi khán giả + nơi tìm hỗ trợ','4 thẻ bẫy để bình chọn; slot mèo; thẻ hỗ trợ: trạm y tế phường/xã, cơ sở cai nghiện tự nguyện','—'),
(7,308,309,'Ánh đèn không khiến ai hết đau','Sân khấu trống, đèn tắt dần; câu kết hiện chữ; end card','—'),
]
PARTS = ['Mở đầu','Cá biệt hay vết dầu loang','Bẫy 1 – Cuộc vui','Bẫy 2 – Chỉ rủ bạn bè thôi mà','Bẫy 3 – Cô đơn sau hào quang','Bẫy 4 – Thử một lần','Cái giá và gia đình','Kết']
rows = []
for k, (p, a, b, v, vis, asset) in enumerate(S, 1):
    rows.append(dict(n=k, part=p, a=a, b=b, s=C[a][0], e=C[b][1], v=v, vis=vis, asset=asset))
# coverage check
cov = sorted({c for r in rows for c in range(r['a'], r['b']+1)})
assert cov == list(range(1, 310)), set(range(1, 310)) - set(cov)
json.dump(dict(rows=rows, parts=PARTS), open('storyboard.json', 'w'), ensure_ascii=False, indent=1)
def esc(s): return s.replace('|', '/')
def table(ps):
    out = '| # | Thời gian | Cue | Lời đọc | Hình ảnh và chuyển động | Asset cần |\n| --- | --- | --- | --- | --- | --- |\n'
    for r in rows:
        if r['part'] in ps:
            out += f"| {r['n']} | {mmss(r['s'])}–{mmss(r['e'])} | {r['a']}–{r['b']} | {esc(r['v'])} | {esc(r['vis'])} | {esc(r['asset'])} |\n"
    return out
md = {}
for p in range(8):
    rs = [r for r in rows if r['part'] == p]
    md[p] = (rs[0]['s'], rs[-1]['e'], len(rs), table([p]))
json.dump({str(k): v for k, v in md.items()}, open('md.json', 'w'), ensure_ascii=False)
for p, (s, e, n, _) in md.items(): print(p, PARTS[p], mmss(s), mmss(e), n)
print(len(rows))
