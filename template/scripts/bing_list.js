// Dán vào javascript_tool của trình duyệt trong app, khi đang ở trang Bing Images đã tìm.
// Liệt kê ảnh ngang (tỉ lệ >= 1.3), bỏ các trang có watermark / trả phí / ảnh AI.
// Sau đó lấy link: JSON.stringify([3,8].map(i=>{const x=window.__all[i-1]; return [i,x.murl,x.purl,x.t]}))
// rồi tải: .venv/bin/python scripts/broll.py add <ID> "<murl>" "<purl>" --title "<t>"
const BAD = /dreamstime|alamy|shutterstock|freepik|vecteezy|istockphoto|gettyimages|123rf|depositphotos|adobe|craiyon|pinterest|storage\.googleapis|canva|bigstock|agefotostock|wallpapercrafter|stockcake|plus\.unsplash|wireimage|zimbio/;
await new Promise(r => setTimeout(r, 1500)); window.scrollBy(0, 3000);
await new Promise(r => setTimeout(r, 1500)); window.scrollTo(0, 0);
window.__all = [...document.querySelectorAll('a.iusc')].map((a, i) => {
  const m = JSON.parse(a.getAttribute('m')); const im = a.querySelector('img');
  return {i: i + 1, murl: m.murl, purl: m.purl, host: new URL(m.purl).hostname.replace('www.', ''),
          ar: im && im.height ? +(im.width / im.height).toFixed(2) : 0, t: (m.t || '').slice(0, 55)};
});
window.__all.filter(x => !BAD.test(x.host) && !BAD.test(x.murl) && x.ar >= 1.3).slice(0, 15)
  .map(x => `${x.i}. [${x.ar}] ${x.host} | ${x.t}`).join('\n')
