
import xml.etree.ElementTree as ET
import pandas as pd

from src.config import (
    BASE_DIR,
    REPORT_DIR,
    IMAGE_DIR,
    MANIFEST_DIR,
    logger
)


def build_manifests():

    xml_files = sorted(REPORT_DIR.rglob("*.xml"))

    image_records = []
    report_records = []

    for xml_file in xml_files:

        root = ET.parse(xml_file).getroot()

        uid_element = root.find("uId")
        iuxr_element = root.find("IUXRId")

        uid = uid_element.get("id") if uid_element is not None else None
        iuxr_id = iuxr_element.get("id") if iuxr_element is not None else None

        sections = {
            item.get("Label", "").upper(): (item.text or "").strip()
            for item in root.findall(".//Abstract/AbstractText")
        }

        findings = sections.get("FINDINGS", "")
        impression = sections.get("IMPRESSION", "")
        indication = sections.get("INDICATION", "")
        comparison = sections.get("COMPARISON", "")

        image_refs = root.findall(".//parentImage")

        valid_image_count = 0

        for image in image_refs:

            image_id = image.get("id")

            if not image_id:
                continue

            image_path = IMAGE_DIR / f"{image_id}.png"

            if not image_path.is_file():
                logger.warning(
                    "Image not found: %s | Report: %s",
                    image_id,
                    xml_file.name
                )
                continue

            valid_image_count += 1

            modality_element = image.find(".//imgModality")
            modality_code = (
                (modality_element.text or "").strip()
                if modality_element is not None
                else ""
            )

            image_records.append({
                "image_id": image_id,
                "image_path": image_path.relative_to(BASE_DIR).as_posix(),
                "report_file": xml_file.name,
                "uid": uid,
                "iuxr_id": iuxr_id,
                "modality_code": modality_code,
                "findings": findings,
                "impression": impression,
                "indication": indication,
                "comparison": comparison
            })

        report_records.append({
            "report_file": xml_file.name,
            "uid": uid,
            "iuxr_id": iuxr_id,
            "image_count": valid_image_count,
            "findings": findings,
            "impression": impression,
            "indication": indication,
            "comparison": comparison
        })

    image_df = pd.DataFrame(image_records)
    report_df = pd.DataFrame(report_records)

    MANIFEST_DIR.mkdir(parents=True, exist_ok=True)

    image_output = MANIFEST_DIR / "medvision_image_manifest.csv"
    report_output = MANIFEST_DIR / "medvision_report_manifest.csv"

    image_df.to_csv(image_output, index=False, encoding="utf-8-sig")
    report_df.to_csv(report_output, index=False, encoding="utf-8-sig")

    print("\n========== MANIFEST GENERATION ==========")

    print("Total XML reports:", len(xml_files))
    print("Image manifest rows:", len(image_df))
    print("Report manifest rows:", len(report_df))

    print("\nImage manifest saved:", image_output)
    print("Report manifest saved:", report_output)

    print("\nReports without valid images:",
          (report_df["image_count"] == 0).sum())

    print("\nMissing Findings:",
          (report_df["findings"].str.strip() == "").sum())

    print("\nMissing Impression:",
          (report_df["impression"].str.strip() == "").sum())

    logger.info("Manifest generation completed.")


if __name__ == "__main__":
    build_manifests()
