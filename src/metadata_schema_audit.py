
import xml.etree.ElementTree as ET
from collections import Counter

from src.config import REPORT_DIR, IMAGE_DIR


def inspect_schema():

    # In Python, rglob stands for recursive glob (from pathlib.Path.rglob), which searches a directory and all of its subdirectories for paths matching a wildcard pattern.
    xml_files = sorted(REPORT_DIR.rglob("*.xml"))
    image_files = list(IMAGE_DIR.rglob("*.png"))

    tag_counts = Counter()
    modality_values = Counter()
    referenced_images = set()

    for xml_file in xml_files:

        root = ET.parse(xml_file).getroot()

        for element in root.iter():
            tag_counts[element.tag] += 1

            if element.tag.lower() == "imgmodality":
                modality_values[(element.text or "").strip()] += 1

        for image in root.findall(".//parentImage"):
            image_id = image.get("id")

            if image_id:
                referenced_images.add(f"{image_id}.png")

    actual_images = {
        image.name for image in image_files
    }

    orphan_images = actual_images - referenced_images

    print("\n========== XML SCHEMA AUDIT ==========")

    print("\nTotal XML files:", len(xml_files))

    print("\nImportant XML tags:")

    for tag, count in tag_counts.most_common(20):
        print(tag, ":", count)

    print("\nModality values:")
    print(modality_values)

    print("\n========== IMAGE FILE AUDIT ==========")

    print("Actual PNG files:", len(actual_images))
    print("Referenced images:", len(referenced_images))
    print("Orphan images:", len(orphan_images))

    if orphan_images:
        print("\nSample orphan images:")
        for image in list(orphan_images)[:10]:
            print(image)


if __name__ == "__main__":
    inspect_schema()
