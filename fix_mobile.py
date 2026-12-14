import pathlib
MOBILE = """
<style>
/* ===== SR MOTORS - MOBILE FIX - DO NOT REMOVE ===== */
@media (max-width: 768px){
  *{max-width:100vw !important}
  html,body{overflow-x:hidden !important}
  #cursorDot,#cursorRing{display:none !important}
  header nav{padding:12px 14px !important;gap:10px !important}
  header nav a[href="index.html"]{font-size:15px !important}
  header nav a[href="index.html"] span:first-child{padding:5px 6px !important;font-size:11px !important}
  main section{padding-top:92px !important;padding-bottom:48px !important}
  h1{font-size:38px !important;line-height:1.08 !important}
  h2{font-size:30px !important;line-height:1.12 !important}
  p{line-height:1.6 !important}
  .grid{grid-template-columns:1fr !important;gap:20px !important}
  .lg\\:col-span-7,.lg\\:col-span-5,.lg\\:col-span-2,.lg\\:col-span-12,.lg\\:col-span-3,.lg\\:col-span-4{grid-column:span 1 !important}
  .lg\\:mt-24,.lg\\:-mt-24,.lg\\:mt-12{margin-top:0 !important}
  #heroStage{max-width:100% !important;margin-top:8px !important}
  #heroStage .absolute{display:none !important}
  #heroImg{aspect-ratio:4/3 !important}
  img{height:auto !important;object-fit:cover !important}
  article img{aspect-ratio:4/3 !important}
  .rounded-\\[2rem\\]{border-radius:20px !important}
  .rounded-\\[2\\.5rem\\]{border-radius:20px !important}
  .px-8{padding-left:16px !important;padding-right:16px !important}
  .px-6{padding-left:14px !important;padding-right:14px !important}
  .py-32{padding-top:56px !important;padding-bottom:56px !important}
  .py-24{padding-top:40px !important;padding-bottom:40px !important}
  .py-28{padding-top:48px !important;padding-bottom:48px !important}
  .gap-16{gap:28px !important}
  .gap-12{gap:24px !important}
  .gap-8{gap:16px !important}
  .mt-12{margin-top:24px !important}
  .mt-10{margin-top:20px !important}
  a[href="cars.html"],a[href="conv.html"],a[href="https://wa.me/254711688666"],a[href="tel:+254787688666"]{width:100% !important;justify-content:center !important;text-align:center !important;padding:14px 18px !important;font-size:15px !important}
  .flex-wrap{flex-wrap:wrap !important}
  #marqueeRow{font-size:16px !important;gap:28px !important}
  .text-\\[17vw\\]{font-size:56px !important;line-height:1 !important}
  .lg\\:text-\\[13rem\\]{font-size:56px !important}
  #toTop{bottom:16px !important;right:16px !important;width:48px !important;height:48px !important}
  #preloader{padding:20px !important}
  footer .grid{grid-template-columns:1fr !important}
  .quote-slide blockquote{font-size:20px !important;line-height:1.4 !important;padding:0 8px !important}
  input,button{font-size:16px !important}
}
@media (max-width: 380px){
  h1{font-size:32px !important}
  h2{font-size:26px !important}
}
</style>
"""
for p in pathlib.Path(".").glob("*.html"):
    t = p.read_text()
    if "MOBILE FIX" in t:
        print("SKIP - already fixed", p.name)
        continue
    if "</head>" in t:
        t = t.replace("</head>", MOBILE + "</head>", 1)
        p.write_text(t)
        print("MOBILE FIXED", p.name)
