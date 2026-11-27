from pathlib import Path
from PIL import Image

def bbox_to_yolo(x1 : float, y1: float, x2: float, y2: float, img_w: int, img_h: int):
    x_center = (x1 + x2) / 2 / img_w
    y_center = (y1 + y2) / 2 / img_h
    width = (x2 - x1) / img_w
    height = (y2 - y1) / img_h
    return x_center, y_center, width, height

def read_coordinates_from_txt(file_path: Path):
    with open(file_path, 'r') as f:
        lines = f.readlines()
    coordinates = []    
    for line in lines:
        line = line.strip()
        parts = line.split(",")
        img_id = parts[0].strip()
        x1,y1,x2,y2 = map(float,parts[1:])
        coordinates.append((img_id,x1,y1,x2,y2))
    return coordinates

def main():
    # dit ga ik later niet gebruiken maar de notebook
    test_file = Path("Casus-B-Image-Processing/data/coords-idc.txt")

    c = read_coordinates_from_txt(test_file)
    print("Ingelzen coördinaten:", c)

if __name__ =="__main__":
    main()