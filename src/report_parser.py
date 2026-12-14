
import xml.etree.ElementTree as ET
from pathlib import Path
from collections import Counter

from src.config import REPORT_DIR, IMAGE_DIR, logger


def audit_reports():
    xml_files = sorted(REPORT_DIR.rglob("*.xml"))

    total_reports = len(xml_files)
    reports_with_images = 0
    reports_with_findings = 0
    reports_with_impression = 0

    total_references = 0
    matched_references = 0
    missing_references = []

    images_per_report = []
    parse_errors = []

    for xml_file in xml_files:
        try:
            root = ET.parse(xml_file).getroot()

            image_refs = root.findall(".//parentImage")
            valid_refs = [
                item.get("id")
                for item in image_refs
                if item.get("id")
            ]

            if valid_refs:
                reports_with_images += 1

            images_per_report.append(len(valid_refs))
            total_references += len(valid_refs)

            for image_id in valid_refs:
                image_path = IMAGE_DIR / f"{image_id}.png"

                if image_path.is_file():
                    matched_references += 1
                else:
                    missing_references.append({
                        "report": xml_file.name,
                        "image_id": image_id
                    })

            sections = {
                item.get("Label", "").upper(): (item.text or "").strip()
                for item in root.findall(
                    ".//Abstract/AbstractText"
                )
            }

            if sections.get("FINDINGS"):
                reports_with_findings += 1

            if sections.get("IMPRESSION"):
                reports_with_impression += 1

        except ET.ParseError as error:
            parse_errors.append((xml_file.name, str(error)))

    print("\n========== MEDVISION AI DATASET AUDIT ==========")

    print("Total XML reports:", total_reports)
    print("Reports with image references:", reports_with_images)
    print("Reports with Findings:", reports_with_findings)
    print("Reports with Impression:", reports_with_impression)

    print("\n========== IMAGE MATCHING ==========")

    print("Total image references:", total_references)
    print("Matched image references:", matched_references)
    print("Missing image references:", len(missing_references))

    if images_per_report:
        print("\n========== IMAGES PER REPORT ==========")
        print("Minimum:", min(images_per_report))
        print("Maximum:", max(images_per_report))
        print(
            "Average:",
            round(sum(images_per_report) / len(images_per_report), 2)
        )

    print("\nXML parsing errors:", len(parse_errors))

    if missing_references:
        print("\nSample missing references:")
        for item in missing_references[:10]:
            print(item)

    if parse_errors:
        print("\nSample parsing errors:")
        for item in parse_errors[:5]:
            print(item)


if __name__ == "__main__":
    audit_reports()
