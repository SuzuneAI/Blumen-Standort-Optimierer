import cv2
import numpy as np

# Laden Sie ein Bild
img = cv2.imread('garten.jpg')

# Wenn das Bild nicht geladen werden konnte, beende das Programm
if img is None:
    print("Fehler: Bild konnte nicht geladen werden!")
    exit()

# Konvertieren Sie in den HSV-Farbraum
img_hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

# Definieren Sie den unteren und oberen Schwellenwert für die Farbe Lila
lower_purple = np.array([120, 50, 50])
upper_purple = np.array([180, 255, 255])

# Erstellen Sie eine Maske
mask = cv2.inRange(img_hsv, lower_purple, upper_purple)

# Führen Sie eine bitweise UND-Operation mit dem Originalbild und der Maske durch
res = cv2.bitwise_and(img, img, mask=mask)

# Anzeigen des Ergebnisses
cv2.imshow('Lila Blumen', res)

cv2.waitKey(0)
cv2.destroyAllWindows()
