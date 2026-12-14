
import requests
import logging
from pathlib import Path
from tqdm import tqdm

from src.config import (
    IMAGE_ARCHIVE_URL,
    REPORT_ARCHIVE_URL,
    RAW_DATA_DIR,
    EXPECTED_IMAGE_ARCHIVE_SIZE,
    EXPECTED_REPORT_ARCHIVE_SIZE,
)

logger = logging.getLogger("MedVisionAI")


def check_url(url):
    """Check whether the dataset URL is accessible."""
    try:
        response = requests.head(url, timeout=30, allow_redirects=True)
        response.raise_for_status()

        size = response.headers.get("Content-Length")

        logger.info("URL accessible: %s", url)
        logger.info("Expected size: %s bytes", size)

        return response.status_code == 200

    except requests.RequestException as error:
        logger.error("URL check failed: %s", error)
        return False


def download_file(url, filename, expected_size):
    """Download a file with resume support."""

    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)

    final_path = RAW_DATA_DIR / filename
    partial_path = RAW_DATA_DIR / f"{filename}.part"

    if final_path.exists():
        if final_path.stat().st_size == expected_size:
            logger.info("Archive already downloaded: %s", filename)
            return final_path

        raise ValueError(f"Existing archive has unexpected size: {filename}")

    downloaded = partial_path.stat().st_size if partial_path.exists() else 0

    headers = {"Range": f"bytes={downloaded}-"} if downloaded else {}

    with requests.get(
        url,
        headers=headers,
        stream=True,
        timeout=(30, 120)
    ) as response:

        if downloaded and response.status_code != 206:
            raise RuntimeError(
                "Server did not support resume. Existing partial file preserved."
            )

        response.raise_for_status()

        total = expected_size

        mode = "ab" if downloaded else "wb"

        with open(partial_path, mode) as file:
            with tqdm(
                total=total,
                initial=downloaded,
                unit="B",
                unit_scale=True,
                desc=filename
            ) as progress:

                for chunk in response.iter_content(chunk_size=1024 * 1024):
                    if chunk:
                        file.write(chunk)
                        file.flush()
                        progress.update(len(chunk))

    actual_size = partial_path.stat().st_size

    if actual_size != expected_size:
        raise ValueError(
            f"Incomplete download: {actual_size}/{expected_size} bytes"
        )

    partial_path.replace(final_path)

    logger.info("Download completed: %s", final_path)

    return final_path


if __name__ == "__main__":

    logger.info("Starting MedVision AI dataset loader")

    if check_url(IMAGE_ARCHIVE_URL):
        logger.info("Image archive URL verified")

    if check_url(REPORT_ARCHIVE_URL):
        logger.info("Report archive URL verified")
