import pathlib
H=open("index.html").read().split("<body>")[0]+"<body style='margin:0;background:#0A0A0C;color:#fff;font-family:system-ui'>"
HDR='<header style="padding:14px 20px;border-bottom:1px solid #222"><b style="font-size:26px">SR <span style="color:#FF2D3F">MOTORS</span><sup style="font-size:8px">TM</sup></b> <span style="color:#A1A1AA;font-size:11px">CARS SALES - GENUINE PARTS - CONVERSION KITS</span></header>'
NAV='<nav style="display:flex;gap:8px;flex-wrap:wrap;padding:12px;justify-content:center"><a href="index.html">Home</a> <a href="cars.html">Car Sales</a> <a href="parts.html">Genuine Parts</a> <a href="conv.html">Conversion Kits</a> <a href="ship.html">Shipping</a></nav>'
F='</body></html>'
def card(img,t,d):
 return f'<div style="border:1px solid #26262A;border-radius:16px;overflow:hidden;background:#141416"><img src="{img}" style="width:100%;height:180px;object-fit:cover"><div style="padding:14px"><b>{t}</b><p style="color:#A1A1AA">{d}</p><a href="https://wa.me/254711688666" style="background:#25D366;color:#000;padding:9px 14px;border-radius:999px;text-decoration:none;font-weight:800">Check on WhatsApp</a></div></div>'
def page(f,title,html):
 pathlib.Path(f).write_text(H+HDR+NAV+f"<main style='max-width:1100px;margin:auto;padding:20px'><h1>{title}</h1>"+html+"</main>"+F)
 print("BUILT",f)
page("ship.html","Shipping & Delivery","<p>Sea: 12-40 days. Air: 1-3 days. Final price confirmed in writing on WhatsApp before payment.</p>")
page("index.html","Home","<h2>FEATURED MACHINE</h2><p>Land Cruiser 300 4x4 VXR (2025) - V6 Twin-Turbo - IN STOCK</p><p><a href='cars.html'>See Cars</a> - <a href='parts.html'>See Parts</a> - <a href='conv.html'>See Conversions</a></p>")
