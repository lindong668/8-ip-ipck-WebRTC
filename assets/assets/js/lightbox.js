/* v1.32 · 文章插图站内放大：点图弹 dialog，地址栏不变、不新窗、不跳裸图片 URL。 */
(function () {
  function ensure() {
    var d = document.getElementById('article-lightbox');
    if (d) return d;
    d = document.createElement('dialog');
    d.id = 'article-lightbox';
    d.setAttribute('aria-label', 'Article illustration');
    var close = document.createElement('button');
    close.type = 'button'; close.className = 'lb-close'; close.setAttribute('aria-label', 'Close');
    close.textContent = '\u00d7';
    var img = document.createElement('img'); img.alt = '';
    d.appendChild(close); d.appendChild(img);
    document.body.appendChild(d);
    close.addEventListener('click', function () { d.close(); });
    d.addEventListener('click', function (e) { if (e.target === d) d.close(); });
    return d;
  }
  document.addEventListener('click', function (e) {
    var t = e.target;
    if (!t || t.tagName !== 'IMG' || !t.classList.contains('article-zoom')) return;
    var d = ensure();
    var big = d.querySelector('img');
    big.src = t.currentSrc || t.src;
    big.alt = t.alt || '';
    if (typeof d.showModal === 'function') d.showModal();
    else d.setAttribute('open', '');
  });
})();
