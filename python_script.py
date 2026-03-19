layer = iface.activeLayer()
total_length = 0

for feature in layer.getFeatures():
    total_length += feature.geometry().length()

print(f"Total Route Length (meters): {total_length:.4f}")
print(f"Total Route Length (kms): {total_length/1000:.4f}")