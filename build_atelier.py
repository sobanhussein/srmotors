import pathlib
CSS="""
*{box-sizing:border-box}body{margin:0;font-family:【entity-Inter¦canonical_name=Inter】,system-ui,sans-serif;background:#0A0A0E;color:#a1a1aa;overflow-x:hidden}
a{color:inherit;text-decoration:none}
h1,h2,h3{font-family:'Space Grotesk',sans-serif;color:#fff}
header{position:fixed;top:0;left:0;right:0;z-index:110;transition:.5s}
.nav{max-width:1440px;margin:auto;display:flex;align-items:center;justify-content:space-between;padding:18px 24px}
.logo{display:flex;align-items:center;gap:10px;font-weight:700;color:#fff;font-size:19px}
.sr{background:#fff;color:#000;padding:6px 9px;border-radius:10px;font-weight:900}
.motors{color:#E11D2E}.tm{font-size:9px;color:#888;margin-left:2px}
.nav a.link{margin:0 16px;font-size:13px;color:#71717a}.nav a.link:hover,.nav a.link.on{color:#fff}
.wa{width:42px;height:42px;border-radius:50%;background:#25D366;display:grid;place-items:center;font-size:20px}
.call{background:#fff;color:#000;padding:10px 18px;border-radius:999px;font-weight:800;font-size:13px}
.hero{max-width:1440px;margin:auto;padding:160px 24px 80px;display:grid;grid-template-columns:1.1fr .9fr;gap:50px;align-items:center;min-height:90vh}
.badge{display:inline-flex;gap:8px;align-items:center;border:1px solid rgba(255,255,255,.12);background:rgba(255,255,255,.03);padding:8px 14px;border-radius:999px;font-size:11px;letter-spacing:.2em;text-transform:uppercase}
h1{font-size:72px;line-height:.95;letter-spacing:-.03em;margin:28px 0 20px}
.outline{color:transparent;-webkit-text-stroke:1.5px rgba(255,255,255,.35)}
.grad{background:linear-gradient(90deg,#E11D2E,#fff,#E11D2E);-webkit-background-clip:text;background-clip:text;color:transparent}
p.lead{font-size:18px;line-height:1.6;max-width:540px;font-weight:300}
.btns{display:flex;gap:14px;flex-wrap:wrap;margin-top:32px}
.btn1{background:#E11D2E;color:#fff;padding:15px 26px;border-radius:999px;font-weight:800}
.btn2{border:1px solid rgba(255,255,255,.2);padding:15px 26px;border-radius:999px;font-weight:700;color:#fff}
.card{background:#0D0D13;border:1px solid rgba(255,255,255,.08);border-radius:28px;padding:22px}
.card img{width:100%;border-radius:20px;display:block;aspect-ratio:4/3;object-fit:cover}
.wrap{max-width:1440px;margin:auto;padding:20px 24px 60px}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}
.grid2{display:grid;grid-template-columns:repeat(2,1fr);gap:22px}
h2{font-size:52px;letter-spacing:-.02em}h3{margin:14px 0 6px;font-size:20px}
.price{color:#fff;font-weight:900;font-size:20px}
.small{color:#71717a;font-size:14px;line-height:1.6}
.blank{height:180px;background:#1A1A1E;border-radius:16px;display:flex;align-items:center;justify-content:center;color:#555;font-weight:800;letter-spacing:.1em}
input,select{width:100%;padding:14px;border-radius:999px;border:1px solid rgba(255,255,255,.12);background:rgba(255,255,255,.04);color:#fff;outline:none;margin:6px 0}
.faq-item{border:1px solid rgba(255,255,255,.08);background:#0D0D13;border-radius:18px;margin-bottom:14px;overflow:hidden}
.faq-toggle{width:100%;background:none;border:0;color:#fff;padding:22px 26px;display:flex;justify-content:space-between;align-items:center;cursor:pointer;font-size:15px;font-weight:600;text-align:left}
.faq-answer{display:none;padding:0 26px 24px;color:#71717a;font-size:14px;line-height:1.6}
.faq-item.open .faq-answer{display:block}
footer{border-top:1px solid rgba(255,255,255,.06);padding:50px 24px 30px;text-align:center;color:#71717a;font-size:13px}
.big{font-size:13vw;line-height:.8;text-align:center;background:linear-gradient(#fff2,#fff0);-webkit-background-clip:text;background-clip:text;color:transparent;font-weight:700}
@media(max-width:900px){.hero{grid-template-columns:1fr;padding-top:130px}h1{font-size:48px}h2{font-size:36px}.grid3,.grid2{grid-template-columns:1fr}.nav a.link{display:none}}
.reveal{opacity:0;transform:translateY(30px);transition:.8s}.reveal.on{opacity:1;transform:none}
"""
JS="""<script>
var p=document.getElementById('preloader');var b=document.getElementById('preloadBar');var c=document.getElementById('preloadCount');var l=0;var t=setInterval(function(){l+=Math.floor(Math.random()*12)+4;if(l>=100)l=100;b.style.width=l+'%';c.textContent=l+'%';if(l>=100){clearInterval(t);setTimeout(function(){p.style.opacity='0';p.style.visibility='hidden';document.body.style.overflow='';},350)}},90);
document.body.style.overflow='hidden';
var o=new IntersectionObserver(function(e){e.forEach(function(x){if(x.isIntersecting){x.target.classList.add('on');o.unobserve(x.target)}})},{threshold:.12});
document.querySelectorAll('.reveal').forEach(function(e){o.observe(e)});
window.addEventListener('scroll',function(){var h=document.documentElement;var max=h.scrollHeight-h.clientHeight;document.getElementById('scrollProgress').style.width=(max>0?(h.scrollTop/max*100):0)+'%';var nav=document.getElementById('navbar');if(h.scrollTop>24){nav.style.background='rgba(10,10,14,.85)';nav.style.backdropFilter='blur(20px)';nav.style.borderBottom='1px solid rgba(255,255,255,.06)'}else{nav.style.background='transparent';nav.style.borderBottom='none'}}, {passive:true});
document.querySelectorAll('.faq-toggle').forEach(function(btn){btn.addEventListener('click',function(){btn.closest('.faq-item').classList.toggle('open')})});
</script>"""
PRE="""<div id=preloader style='position:fixed;inset:0;z-index:300;background:#0A0A0E;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:20px'><div style='display:flex;gap:10px;align-items:center'><span style='background:#fff;color:#000;padding:8px 10px;border-radius:12px;font-weight:900'>SR</span><span style='color:#fff;font-weight:700;font-size:24px'>SR <span style='color:#E11D2E'>MOTORS</span></span></div><div style='height:1px;width:200px;background:rgba(255,255,255,.1)'><div id=preloadBar style='height:100%;width:0;background:#E11D2E'></div></div><p id=preloadCount style='color:#71717a;font-size:12px;letter-spacing:.3em'>0%</p></div><div style='position:fixed;top:0;left:0;right:0;height:2px;z-index:120'><div id=scrollProgress style='height:100%;width:0;background:linear-gradient(90deg,#E11D2E,#fff,#E11D2E)'></div></div>"""
def head(title):
    return f"<!DOCTYPE html><html><head><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><title>{title}</title><link href='https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&family=Space+Grotesk:wght@500;600;700&display=swap' rel='stylesheet'><style>{CSS}</style></head><body>{PRE}"
def nav(on):
    links=[("index.html","Home"),("cars.html","Car Sales"),("parts.html","Genuine Parts"),("conv.html","Conversion Kits"),("ship.html","Shipping & Delivery")]
    ls="".join([f"<a class='link {'on' if h==on else ''}' href='{h}'>{t}</a>" for h,t in links])
    return f"<header id=navbar><div class=nav><a class=logo href=index.html><span class=sr>SR</span> SR <span class=motors>MOTORS</span><span class=tm>TM</span></a><div>{ls}</div><div style='display:flex;gap:12px;align-items:center'><a class=wa href='https://wa.me/254711688666' aria-label='WhatsApp'>💬</a><a class=call href='tel:+254787688666'>Call</a></div></div></header>"
def foot(faq=""):
    return f"<div class=wrap>{faq}</div><footer><b style='color:#fff'>SR MOTORS</b> — CARS SALES • GENUINE PARTS • CONVERSION KITS<br><br>WhatsApp via icon above • Call 0787 688 666 • Final price / timeline confirmed in writing on WhatsApp before payment.<br><div class=big>SR MOTORS</div><p>© 2026 SR MOTORS. All rights reserved.</p></footer>{JS}</body></html>"
FAQ="<h2>Questions, answered.</h2><div class='faq-item'><button class=faq-toggle>How do I confirm price / availability? <span>+</span></button><div class=faq-answer>Message on 【entity-WhatsApp¦canonical_name=WhatsApp】. Final price / timeline is confirmed in writing before any payment.</div></div><div class='faq-item'><button class=faq-toggle>Are parts genuine? <span>+</span></button><div class=faq-answer>Yes. Photos only where we have them. Blank = NO PHOTO YET.</div></div><div class='faq-item'><button class=faq-toggle>How long is shipping? <span>+</span></button><div class=faq-answer>Sea: 12-40 days port-to-port + 3-14 working days clearance. Total 3-10 weeks. Air: 1-3 days flight, 2-4 business days door-to-door.</div></div><div class='faq-item'><button class=faq-toggle>What does LC200 to LC300 conversion include? <span>+</span></button><div class=faq-answer>Full kit: front bumper, grille, headlights, bonnet, fenders, rear bumper, tail lights, mirrors — fitted and painted. Front-only and rear-only also available.</div></div>"
# HOME
home=head("SR MOTORS - Cars, Parts, Conversion Kits")
home+=nav("index.html")
home+=f"""<section class=hero><div><span class=badge>✳ Flagship Dealer • Mombasa • Export Ready</span><h1>We make brands<br><span class=outline>feel</span> <span class=grad>inevitable.</span></h1><p class=lead>We sell what we'd drive ourselves. Real stock. Real genuine parts. Real LC200 to LC300 conversions — fitted and painted.</p><div class=btns><a class=btn1 href=cars.html>View Car Sales →</a><a class=btn2 href=parts.html>View Genuine Parts</a></div><p class=small style='margin-top:18px'>Home is showcase / variety — different colours and models, labelled not for sale. Car Sales page is real stock.</p></div><div class='card reveal'><img src=images/lc300.jpg><h3>LC300 VXR 2025 — Showcase</h3><p class=small>Showcase only. See Car Sales for real stock.</p><div class=btns><a class=btn1 href=cars.html>See Real Stock</a></div></div></section><div class=wrap><h2 class=reveal>Proof,<br><span class=outline>not promises.</span></h2><div class=grid3><div class='card reveal'><img src=images/prado.jpg><h3>Prado J150</h3><p class=small>Showcase variety</p></div><div class='card reveal'><img src=images/fortuner.jpg><h3>Fortuner 2.8GD-6</h3><p class=small>Showcase variety</p></div><div class='card reveal'><img src=images/hilux.jpg><h3>Hilux KUN26</h3><p class=small>Showcase variety</p></div></div><h2 class=reveal style='margin-top:70px'>Everything a flagship dealer needs.</h2><div class=grid3><div class='card reveal'><h3>Car Sales</h3><p class=small>Real stock only. LC300, Prado, Fortuner, Hilux.</p><p><a href=cars.html style='color:#fff;font-weight:800'>View Cars →</a></p></div><div class='card reveal'><h3>Genuine Parts</h3><p class=small>Photos only where we have them. Blank where not.</p><p><a href=parts.html style='color:#fff;font-weight:800'>View Parts →</a></p></div><div class='card reveal'><h3>Conversion Kits</h3><p class=small>LC200 to LC300 — full, front-only, rear-only.</p><p><a href=conv.html style='color:#fff;font-weight:800'>View Conversions →</a></p></div></div></div>"""
home+=foot(FAQ)
pathlib.Path("index.html").write_text(home)
# CARS
cars=head("SR MOTORS - Car Sales")
cars+=nav("cars.html")
cars+=f"""<div class=wrap style='padding-top:150px'><h1>Car Sales<br><span class=grad>Real stock.</span></h1><p class=lead>Confirm availability + final price in writing on WhatsApp before payment.</p><div class=grid2 style='margin-top:30px'><div class='card reveal'><img src=images/lc300.jpg><h3>【entity-Toyota¦canonical_name=Toyota】 Land Cruiser LC300 VXR 2025</h3><p class=price>Price on 【entity-WhatsApp¦canonical_name=WhatsApp】</p><p class=small>Real stock.</p></div><div class='card reveal'><img src=images/prado.jpg><h3>【entity-Toyota¦canonical_name=Toyota】 Prado J150</h3><p class=price>Price on 【entity-WhatsApp¦canonical_name=WhatsApp】</p><p class=small>Real stock.</p></div><div class='card reveal'><img src=images/fortuner.jpg><h3>Toyota Fortuner 2.8GD-6 4x4 2022</h3><p class=price>Price on WhatsApp</p><p class=small>Real stock.</p></div><div class='card reveal'><img src=images/hilux.jpg><h3>Toyota Hilux KUN26 3.0 G 4x4</h3><p class=price>Price on WhatsApp</p><p class=small>Real stock.</p></div></div></div>"""
cars+=foot()
pathlib.Path("cars.html").write_text(cars)
# PARTS
parts=head("SR MOTORS - Genuine Parts")
parts+=nav("parts.html")
parts+=f"""<div class=wrap style='padding-top:150px'><h1>Genuine Parts<br><span class=grad>Photos only where we have them.</span></h1><p class=lead>Blank = NO PHOTO YET. Send a photo on WhatsApp and we fill it.</p><h2>With Photo</h2><div class=grid2><div class='card reveal'><img src=images/lc300.jpg><h3>LC300 Headlight</h3><p class=small>From LC300 upload</p></div><div class='card reveal'><img src=images/prado.jpg><h3>Grille</h3><p class=small>From Prado upload</p></div></div><h2 style='margin-top:40px'>No Photo Yet</h2><div class=grid3><div class='card reveal'><div class=blank>NO PHOTO YET</div><h3>Tail Lights</h3></div><div class='card reveal'><div class=blank>NO PHOTO YET</div><h3>Bumpers</h3></div><div class='card reveal'><div class=blank>NO PHOTO YET</div><h3>Suspension / Brakes / Filters / Engine</h3></div></div></div>"""
parts+=foot()
pathlib.Path("parts.html").write_text(parts)
# CONV
conv=head("SR MOTORS - Conversion Kits")
conv+=nav("conv.html")
conv+=f"""<div class=wrap style='padding-top:150px'><h1>LC200 to LC300<br><span class=grad>Conversion Kits.</span></h1><p class=lead>Fitted and painted. Final price / timeline confirmed in writing on WhatsApp before payment.</p><div class=grid3 style='margin-top:30px'><div class='card reveal'><h3>Full Kit</h3><p class=small>Front bumper, grille, headlights, bonnet, fenders, rear bumper, tail lights, mirrors. Fitted + painted.</p><p class=price>Quote on WhatsApp</p></div><div class='card reveal'><h3>Front-Only</h3><p class=small>Front bumper, grille, headlights, bonnet, fenders.</p><p class=price>Quote on WhatsApp</p></div><div class='card reveal'><h3>Rear-Only</h3><p class=small>Rear bumper, tail lights, mirrors.</p><p class=price>Quote on WhatsApp</p></div></div></div>"""
conv+=foot()
pathlib.Path("conv.html").write_text(conv)
# SHIP
ship=head("SR MOTORS - Shipping & Delivery")
ship+=nav("ship.html")
ship+=f"""<div class=wrap style='padding-top:150px'><h1>Shipping &<br><span class=grad>Delivery.</span></h1><p class=lead>Indicative only. Final price / timeline confirmed in writing on WhatsApp before payment.</p><div class='card reveal' style='margin-top:30px'><h3>Calculator</h3><label class=small>Method</label><select id=m><option value=sea>Sea — Port to Port</option><option value=air>Air — Door to Door</option></select><label class=small>Weight (kg) — Air only</label><input id=w type=number value=10><p id=out class=small></p><button class=btn1 onclick="calc()" style='border:0;cursor:pointer'>Calculate</button></div><div class=grid2 style='margin-top:20px'><div class='card reveal'><h3>Sea</h3><p class=small>Port-to-port 12-40 days. Clearance 3-14 working days. Total 3-10 weeks.</p></div><div class='card reveal'><h3>Air</h3><p class=small>Flight 1-3 days. Door-to-door 2-4 business days. Indicative USD 3.50-7.50 / kg, chargeable weight.</p></div></div><p class=small style='margin-top:20px'>Disclaimer: Estimates only. Customs, duties, clearance and delivery vary by destination, weight, size and carrier. No payment until final quote confirmed in writing on WhatsApp.</p></div><script>function calc(){{let m=document.getElementById('m').value;let w=parseFloat(document.getElementById('w').value||0);let o=document.getElementById('out');if(m=='sea')o.textContent='Sea: 12-40 days port-to-port + 3-14 working days clearance. Total 3-10 weeks. Quote on WhatsApp.';else o.textContent='Air: 1-3 days flight + 2-4 business days door-to-door. Indicative $'+(w*3.5).toFixed(2)+' - $'+(w*7.5).toFixed(2)+' for '+w+'kg. Final quote on WhatsApp.'}}</script>"""
ship+=foot()
pathlib.Path("ship.html").write_text(ship)
print("ATELIER DONE")
