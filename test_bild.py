import cv2

# Bild laden
img = cv2.imread('~/projekte/Blumen-Standort-Optimierer/Garten.jpg')

# Überprüfen, ob das Bild geladen wurde
if img is None:
    print("Fehler: Bild konnte nicht geladen werden.")
else:
    # Bild anzeigen
    cv2.imshow('Garten', img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
