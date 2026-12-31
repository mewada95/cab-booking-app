import glob, os

PIXEL_SNIPPET = """  <!-- Meta Pixel Code -->
  <script>
  !function(f,b,e,v,n,t,s)
  {if(f.fbq)return;n=f.fbq=function(){n.callMethod?
  n.callMethod.apply(n,arguments):n.queue.push(arguments)};
  if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';
  n.queue=[];t=b.createElement(e);t.async=!0;
  t.src=v;s=b.getElementsByTagName(e)[0];
  s.parentNode.insertBefore(t,s)}(window, document,'script',
  'https://connect.facebook.net/en_US/fbevents.js');
  fbq('init', '1435686825103878');
  fbq('track', 'PageView');
  </script>
  <noscript><img height="1" width="1" style="display:none"
  src="https://www.facebook.com/tr?id=1435686825103878&ev=PageView&noscript=1"
  /></noscript>
  <!-- End Meta Pixel Code -->
  <script>
  (function () {
    document.addEventListener('click', function (e) {
      try {
        if (typeof fbq !== 'function') return;
        var a = e.target && e.target.closest ? e.target.closest('a[href]') : null;
        if (!a) return;
        var href = (a.getAttribute('href') || '').trim().toLowerCase();
        var page = window.location.pathname || '/';
        if (href.indexOf('wa.me/91') !== -1 || href.indexOf('api.whatsapp.com/send?phone=') !== -1) {
          fbq('track', 'Contact', { content_name: 'WhatsApp', content_category: page });
        } else if (href.indexOf('tel:') === 0) {
          fbq('track', 'Contact', { content_name: 'Phone Call', content_category: page });
        }
      } catch (_) {}
    }, true);
  })();
  </script>
</head>"""

targets = sorted(set(glob.glob("*-cab.html") + ["routes.html", "route.html"]))
updated, skipped = 0, 0

for path in targets:
    if not os.path.exists(path):
        continue
    with open(path, "r", encoding="utf-8") as f:
        html = f.read()
    if "1435686825103878" in html:
        skipped += 1
        continue
    if "</head>" not in html:
        skipped += 1
        continue
    html = html.replace("</head>", PIXEL_SNIPPET, 1)
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    updated += 1

print(f"Done! Updated: {updated} pages | Skipped: {skipped} pages")
