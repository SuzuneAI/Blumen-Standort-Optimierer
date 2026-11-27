# Wasserflächen ignorieren
    if avg_x < -5 or avg_x > 15 or avg_z < -5 or avg_z > 15:
        return None, None
    # Pufferzone um den Teich
    if -5 < avg_x < 5 and -5 < avg_z < 5: # Teich-Pufferzone
        return None, None
    return avg_x, avg_z
