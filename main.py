import cv2

def farberkennung(bildpfad):
    bild = cv2.imread(bildpfad)
    if bild is None:
        print("Fehler: Bild konnte nicht geladen werden.")
        return

    # Konvertiere das Bild von BGR zu HSV
    hsv = cv2.cvtColor(bild, cv2.COLOR_BGR2HSV)

    # Definiere den unteren und oberen Schwellwert für den Farbbereich (z.B. Grün)
    unterer_schwellwert = (35, 50, 50)
    oberer_schwellwert = (85, 255, 255)

    # Erstelle eine Maske, die nur Pixel innerhalb des Farbbereichs anzeigt
    maske = cv2.inRange(hsv, unterer_schwellwert, oberer_schwellwert)

    # Wende die Maske auf das Originalbild an
    ergebnis = cv2.bitwise_and(bild, bild, mask=maske)

    # Zeige das Ergebnis an
    cv2.imshow("Farberkennung", ergebnis)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

# Beispielaufruf
farberkennung("testbild.jpg")
