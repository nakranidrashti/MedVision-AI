from pathlib import Path

import pandas as pd

from src.config import BASE_DIR, MANIFEST_DIR, logger


def validate_manifests():

    image_file = MANIFEST_DIR / "medvision_image_manifest.csv"
    report_file = MANIFEST_DIR / "medvision_report_manifest.csv"

    image_df = pd.read_csv(image_file)
    report_df = pd.read_csv(report_file)

    print("\n========== MANIFEST VALIDATION ==========")

    # 1. Row counts
    print("\n--- Row Count Check ---")
    print("Image rows:", len(image_df))
    print("Report rows:", len(report_df))

    # 2. Duplicate image IDs
    duplicate_images = image_df["image_id"].duplicated().sum()

    print("\n--- Duplicate Check ---")
    print("Duplicate image IDs:", duplicate_images)

    # 3. Image file existence
    missing_files = (
        ~image_df["image_path"].apply(
            lambda path: (BASE_DIR / path).is_file()
        )
    ).sum()

    print("\n--- Image File Check ---")
    print("Missing image files:", missing_files)

    # 4. Report mapping validation
    report_names = set(report_df["report_file"])

    unmatched_reports = (
        ~image_df["report_file"].isin(report_names)
    ).sum()

    print("\n--- Report Mapping Check ---")
    print("Images without matching report:", unmatched_reports)

    # 5. Image count consistency
    total_report_images = report_df["image_count"].sum()

    print("\n--- Image Count Consistency ---")
    print("Image manifest rows:", len(image_df))
    print("Sum of report image counts:", total_report_images)

    # 6. Missing clinical sections
    missing_findings = image_df["findings"].fillna("").str.strip().eq("").sum()
    missing_impression = image_df["impression"].fillna("").str.strip().eq("").sum()

    print("\n--- Clinical Text Check ---")
    print("Image rows with missing Findings:", missing_findings)
    print("Image rows with missing Impression:", missing_impression)

    # 7. Overall validation
    checks = {
        "Image row count": len(image_df) == 7470,
        "Report row count": len(report_df) == 3955,
        "Duplicate image IDs": duplicate_images == 0,
        "Missing image files": missing_files == 0,
        "Unmatched reports": unmatched_reports == 0,
        "Image count consistency": total_report_images == len(image_df)
    }

    print("\n========== FINAL VALIDATION ==========")

    for check, passed in checks.items():
        print(f"{check}: {'PASS' if passed else 'FAIL'}")

    if all(checks.values()):
        print("\nALL STRUCTURAL VALIDATION CHECKS PASSED.")
        logger.info("Manifest validation successful.")
    else:
        print("\nVALIDATION FAILED. Review the checks above.")
        logger.warning("Manifest validation requires attention.")


if __name__ == "__main__":
    validate_manifests()
