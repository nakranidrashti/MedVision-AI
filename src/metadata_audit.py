
import xml.etree.ElementTree as ET
from pathlib import Path
from collections import Counter

from src.config import REPORT_DIR


def inspect_metadata():
    xml_files = sorted(REPORT_DIR.rglob("*.xml"))

    uid_values = Counter()
    # IUXRId - Indiana University X-ray record identifier
    iuxr_values = Counter()
    image_ids = Counter()

    for file in xml_files:
        root = ET.parse(file).getroot()

        uid = root.find("uId")
        iuxr = root.find("IUXRId")

        if uid is not None:
            uid_values[uid.get("id")] += 1

        if iuxr is not None:
            iuxr_values[iuxr.get("id")] += 1

        for image in root.findall(".//parentImage"):
            image_id = image.get("id")
            if image_id:
                image_ids[image_id] += 1

    print("\n========== METADATA AUDIT ==========")
    print("XML reports:", len(xml_files))
    print("Unique uId values:", len(uid_values))
    print("Unique IUXRId values:", len(iuxr_values))
    print("Unique image references:", len(image_ids))

    print("\nSample uId values:")
    print(uid_values.most_common(10))

    print("\nSample IUXRId values:")
    print(iuxr_values.most_common(10))

    print("\nDuplicate image references:")
    print(sum(count > 1 for count in image_ids.values()))


if __name__ == "__main__":
    inspect_metadata()
