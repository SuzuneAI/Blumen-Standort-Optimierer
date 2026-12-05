# Einfaches Python-Skript zur Farberkennung

import cv2

# Bild laden
img = cv2.imread('/home/ubuntu/projekte/Blumen-Standort-Optimierer/garten.jpg')

# Pixel-Farbe erhalten (z.B. Pixel bei (100, 100))
if img is not None:
    (b, g, r) = img[100, 100]
else:
    print("Fehler: Bild konnte nicht geladen werden!")
    exit()

# Ausgabe
print("R=", r)
print("G=", g)
print("B=", b)

# Bild anzeigen (optional)
cv2.imshow("Bild", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
