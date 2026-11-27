import cv2
import numpy as np

# Bild laden
img = cv2.imread('/home/ubuntu/projekte/Blumen-Standort-Optimierer/bilder/rosen.jpg')

# In HSV konvertieren
img_hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

# Definieren des unteren und oberen Farbbereichs für Rot
lower_red = np.array([0, 100, 100])
upper_red = np.array([10, 255, 255])

# Maske erstellen
mask = cv2.inRange(img_hsv, lower_red, upper_red)

# Maske auf das Originalbild anwenden
result = cv2.bitwise_and(img, img, mask=mask)

# Ergebnisse anzeigen
cv2.imshow('Originalbild', img)
cv2.imshow('Maske', mask)
cv2.imshow('Ergebnis', result)

cv2.waitKey(0)
cv2.destroyAllWindows()

# TODO: Weitere Farben hinzufügen und die Blumen erkennen
