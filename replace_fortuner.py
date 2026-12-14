import pathlib, re
for p in pathlib.Path(".").glob("*.html"):
    t = p.read_text()
    orig = t
    # Images: point to the new 70 Series photo
    t = t.replace("images/fortuner.jpg", "images/lc70.jpg")
    t = t.replace("fortuner.jpg", "lc70.jpg")
    # Full names / specs
    t = t.replace("Toyota Fortuner 2.8GD-6 4x4 2022", "Toyota Land Cruiser 70 Series")
    t = t.replace("Fortuner 2.8GD-6 4x4 2022", "Land Cruiser 70 Series")
    t = t.replace("Fortuner 2.8GD-6", "Land Cruiser 70 Series")
    t = t.replace("FORTUNER 2.8GD-6", "LAND CRUISER 70 SERIES")
    t = t.replace("Fortuner 4x4", "Land Cruiser 70")
    t = t.replace("Fortuner", "Land Cruiser 70")
    t = t.replace("FORTUNER", "LAND CRUISER 70")
    # Hero / proof row labels
    t = t.replace("LC300 • Prado • Fortuner • Hilux", "LC300 • Prado • Land Cruiser 70 • Hilux")
    t = t.replace("LC300 • Prado • Land Cruiser 70 • Hilux", "LC300 • Prado • Land Cruiser 70 • Hilux")
    # Alt text cleanup - no doubled words
    t = t.replace("Land Cruiser Land Cruiser 70", "Land Cruiser 70")
    t = t.replace("Toyota Toyota", "Toyota")
    if t != orig:
        p.write_text(t)
        print("UPDATED", p.name)
