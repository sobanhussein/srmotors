import pathlib
H="<html><head><meta charset=utf-8><title>SR MOTORS - Parts</title></head><body style='margin:0;background:#0D0D0F;color:#fff;font-family:system-ui'>"
NAV="<nav><a href=index.html>Home</a> <a href=cars.html>Cars</a> <a href=parts.html>Parts</a> <a href=conv.html>Conv</a> <a href=ship.html>Ship</a></nav>"
B="<main style='max-width:1100px;margin:auto;padding:20px'><h1>Genuine Parts</h1>"
B+="<h2>With Photo</h2><img src=images/lc300.jpg style='width:100%;max-width:320px;border-radius:16px'><p>LC300 Headlight - from LC300 upload</p>"
B+="<img src=images/prado.jpg style='width:100%;max-width:320px;border-radius:16px'><p>Grille - from Prado upload</p>"
B+="<h2>No Photo Yet - Blank</h2><div style='height:160px;background:#1A1A1E;border-radius:16px;display:flex;align-items:center;justify-content:center;color:#555'>NO PHOTO YET - Tail Lights / Bumpers / Suspension / Brakes / Filters / Engine</div></main>"
pathlib.Path("parts.html").write_text(H+NAV+B+"</body></html>")
print("FIXED")
