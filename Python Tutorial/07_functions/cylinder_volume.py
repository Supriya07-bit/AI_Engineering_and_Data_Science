#cylinder volume = pi * (r * r) * h

def find_cylinder_volume(radius, height):
    print("radius:", radius, "height:", height)
    volume = 3.14 *(radius**2)*height
    return volume

r = 10
h = 7

volume = find_cylinder_volume(r, h)
print(volume)