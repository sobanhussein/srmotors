import pathlib, re
# Remove leaked 【entity-Name¦canonical_name=Name】 codes, keep only the clean display name
# e.g. 【entity-Toyota¦canonical_name=Toyota】 -> Toyota
# e.g. 【entity-WhatsApp¦canonical_name=WhatsApp】 -> WhatsApp
pat1 = re.compile(r'【entity-([^¦\]]+)¦canonical_name=[^】]+】')
pat2 = re.compile(r'【[^】]*】')  # any other leftover 【...】 marker
pat3 = re.compile(r'【|】|¦|canonical_name=')  # stray fragments
for p in pathlib.Path(".").glob("*.html"):
    t = p.read_text()
    orig = t
    t = pat1.sub(r'\1', t)
    t = pat2.sub('', t)
    t = pat3.sub('', t)
    if t != orig:
        p.write_text(t)
        print("STRIPPED", p.name)
