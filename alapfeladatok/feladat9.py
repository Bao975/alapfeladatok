fogyasztas = float(input("Fogyasztás (l/100km): "))
ar = float(input("Benzin ára (Ft/l): "))
tav = float(input("Távolság (km): "))

uzemanyag = tav / 100 * fogyasztas
koltseg = uzemanyag * ar

print("Útiköltség:", koltseg, "Ft")

