// Menu bar of the wireframe pages, and the old single-page links (wireframes.html#s5-6) sent to the page that holds the frame.
(function () {
  var PAGES = [{"f": "start", "t": "Đăng nhập", "n": "8.0 8.1 8.4 8.6 8.7"}, {"f": "period", "t": "Kỳ đang theo dõi", "n": "5.0 5.1 5.4 5.5 5.9 5.11"}, {"f": "goals", "t": "Mục tiêu", "n": "5.2 5.6 5.7"}, {"f": "stats", "t": "Thống kê", "n": "5.3"}, {"f": "savings", "t": "Tiết kiệm", "n": "7.0–7.4 5.10"}, {"f": "periods", "t": "Menu & kỳ", "n": "2.0 2.1 4.0–4.3"}, {"f": "settings", "t": "Cài đặt & tài khoản", "n": "6.0–6.6 8.2 8.3"}, {"f": "admin", "t": "Quản trị", "n": "9.0–9.3"}, {"f": "system", "t": "Thông báo & lỗi", "n": "không đánh số"}];
  // which page holds a frame: by screen number (s5-6b → 5.6), so new variants of a screen need no change here
  var BY_NUM = { '8.0': 'start', '8.1': 'start', '8.4': 'start', '8.6': 'start', '8.7': 'start', '5.0': 'period', '5.1': 'period', '5.4': 'period', '5.5': 'period',
    '5.9': 'period', '5.11': 'period', '5.2': 'goals', '5.6': 'goals', '5.7': 'goals', '5.3': 'stats', '5.10': 'savings', '7': 'savings',
    '2': 'periods', '4': 'periods', '6': 'settings', '8.2': 'settings', '8.3': 'settings', '9': 'admin' };
  var OTHER = { toast: 'period', upd: 'system', 'upd-b': 'system', 'upd-c': 'system', 'err-boot': 'system', 'err-crash': 'system' };
  function pageOf(id) {
    if (OTHER[id]) return OTHER[id];
    var m = /^[sd](\d+)-(\d+)/.exec(id);
    return m && (BY_NUM[m[1] + '.' + m[2]] || BY_NUM[m[1]]);
  }
  var inSub = /\/wireframes\/[^/]*$/.test(location.pathname);
  var here = inSub ? location.pathname.split('/').pop().replace('.html', '') : '';
  var pre = inSub ? '' : 'wireframes/';
  var id = decodeURIComponent(location.hash.slice(1));
  if (id && !document.getElementById(id) && pageOf(id) && pageOf(id) !== here) {
    location.replace(pre + pageOf(id) + '.html#' + id);
    return;
  }
  var h = '<a class="home' + (here ? '' : ' on') + '" href="' + (inSub ? '../wireframes.html' : 'wireframes.html') + '">Sổ chi tiêu · Wireframes</a>';
  PAGES.forEach(function (p) {
    h += '<a href="' + pre + p.f + '.html"' + (p.f === here ? ' class="on"' : '') + '>' + p.t + '<small>' + p.n + '</small></a>';
  });
  document.currentScript.insertAdjacentHTML('afterend', '<nav class="wf-nav">' + h + '</nav>');
  window.WF_PAGES = PAGES;
})();
