import cv2
import numpy as np

img = cv2.imread('downloads/testbild.jpg' )

if img is None:
    print("Fehler: Bild konnte nicht geladen werden!")
else:
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    cv2.imwrite('downloads/testbild_grau.jpg', gray)
    print("Bild erfolgreich in Graustufen konvertiert und gespeichert!")
