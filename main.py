# Algorithmus zur Standortoptimierung implementiert! Jetzt noch die Ergebnisse visualisieren.

# Daten aus Datei lesen
def read_flower_data(filepath):
    flowers = {}
    with open(filepath, 'r') as f:
        for line in f:
            if ':' in line:
                name, coords = line.strip().split(':')
                x, z = map(float, coords.split(','))
                flowers[name] = (x, z)
    return flowers

# Beispiel-Funktion zur Berechnung der optimalen Position (hier einfach der Mittelwert)
def calculate_optimal_position(flowers):
    x_coords = [flower[0] for flower in flowers.values()]
    z_coords = [flower[1] for flower in flowers.values()]
    avg_x = sum(x_coords) / len(x_coords)
    avg_z = sum(z_coords) / len(z_coords)
    return avg_x, avg_z


if __name__ == '__main__':
    flower_data = read_flower_data('blumen.txt')
    optimal_position = calculate_optimal_position(flower_data)
    print(f"Optimale Position: {optimal_position}")
