// Cảnh mẫu 10 giây: vùng văn hóa chữ Hán và vùng ảnh hưởng Ấn Độ quanh Việt Nam. Chỉ là ví dụ: đừng dùng lại câu chuyện, mốc giờ hay bố cục.
// Tọa độ địa lý: lon, lat (độ). Vị trí trên màn hình: at:[x, y] theo tỉ lệ 0..1 của khung (chạy được cả khổ ngang lẫn dọc).
window.SCENE = {
  duration: 10, fps: 30,
  camera: [{t: 0, lon: 106, lat: 19, zoom: 3.55}, {t: 10, lon: 108, lat: 17.8, zoom: 3.83}],
  coast: {t: .15, dur: 1.9},
  regions: [
    {names: ['China', 'Hong Kong', 'Macao', 'Taiwan', 'North Korea', 'South Korea', 'Japan', 'Mongolia'], color: '#e6bd6a', from: [110, 33], t: 3.0, dur: 2.2},
    {names: ['India', 'Sri Lanka', 'Bangladesh', 'Nepal', 'Bhutan', 'Myanmar', 'Thailand', 'Laos', 'Cambodia', 'Malaysia', 'Indonesia', 'Brunei'], color: '#86bba9', from: [80, 21], t: 5.3, dur: 2.2},
    {names: ['Vietnam'], color: '#c8412e', from: [106, 17], t: 1.1, dur: 1.2, alpha: .95, bleed: 5, outline: true}],
  waves: [[118,18,1.4],[112,6,1.5],[93,10,1.6],[86,15,1.6],[124,26,1.7],[132,30,1.8],[121,12,1.9],[104,4,1.9],[80,6,2.0],[128,20,2.1]],
  mountains: [[88,31,1.2,1.5],[94,33,1,1.6],[98,29,1.1,1.7],[84,30,.9,1.8],[102,35,.8,1.9],[106,40,.8,2.0],[91,36,.9,2.0],[100,26,.8,2.1],[110,27,.7,2.2],[76,34,.9,2.3]],
  labels: [
    {text: 'VIỆT NAM', lon: 104.2, lat: 21.8, dx: -70, dy: 8, color: '#8a2a1c', t: 1.8},
    {text: 'LÀO', lon: 102.6, lat: 19.6, size: 17, t: 2.0}, {text: 'THÁI LAN', lon: 100.6, lat: 15.3, size: 17, t: 2.1},
    {text: 'CAMPUCHIA', lon: 104.6, lat: 12.6, size: 17, t: 2.2}, {text: 'Biển Đông', lon: 115.5, lat: 13.2, size: 22, color: '#3f7f78', t: 2.8},
    {text: 'VÙNG VĂN HÓA CHỮ HÁN', at: [.36, .13], size: 54, color: '#7a4b12', sub: 'Sinosphere', underline: '#e2a93e', title: 1, t: 3.5, portrait: {at: [.5, .1], size: 64}},
    {text: 'ẤN ĐỘ', lon: 79.5, lat: 22.5, size: 22, color: '#245f57', t: 5.6},
    {text: 'VÙNG ẢNH HƯỞNG ẤN ĐỘ', at: [.22, .9], size: 48, color: '#245f57', sub: 'Indosphere', underline: '#5fa596', title: 1, t: 5.8, portrait: {at: [.5, .87], size: 58}},
    {text: 'gió phương Tây', lon: 67, lat: 16, size: 24, color: '#2f4f78', t: 8.3}],
  stamps: [{ch: '中', lon: 104, lat: 31.5, t: 4.0}, {ch: '韓', lon: 127.6, lat: 37, t: 4.25}, {ch: '日', lon: 138.5, lat: 36.2, t: 4.5}],
  // khổ dọc: camera riêng, gần hơn một chút
  portrait: {camera: [{t: 0, lon: 105.5, lat: 18.5, zoom: 4.6}, {t: 10, lon: 106.5, lat: 17, zoom: 5.0}]},
  arrows: [{pts: [[63, 13], [82, 2.5], [104.4, 8.9]], t: 7.4, dur: 1.5}]
};
