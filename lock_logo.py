import pathlib, re
# EXACT LOCKED LOGO - as designed, do not restyle
# White block SR in black + SR in white + MOTORS in red + TM tiny faint - all one line, same height/weight
LOCKED = """<a href="index.html" class="flex items-center gap-2.5 whitespace-nowrap leading-none" style="font-family:Georgia,'Times New Roman',serif"><span class="bg-white text-black px-2 py-1 rounded-lg font-black text-sm leading-none" style="font-family:Georgia,'Times New Roman',serif">SR</span><span class="text-lg font-bold text-white leading-none" style="font-family:Georgia,'Times New Roman',serif">SR <span class="text-[#E11D2E]">MOTORS</span></span><span class="text- text-zinc-500 leading-none" style="font-family:Georgia,'Times New Roman',serif">TM</span></a>"""

for p in pathlib.Path(".").glob("*.html"):
    t = p.read_text()
    orig = t
    # Replace any header logo anchor that links to index.html and contains SR MOTORS
    # Match from <a href="index.html" ...> up to </a> where it contains MOTORS, only first occurrence (header)
    t2, n = re.subn(r'<a href="index\.html"[^>]*>.*?MOTORS.*?</a>', LOCKED, t, count=1, flags=re.DOTALL)
    if n and t2 != orig:
        p.write_text(t2)
        print("LOGO LOCKED", p.name)
    else:
        print("LOGO ALREADY LOCKED / CHECK", p.name)
