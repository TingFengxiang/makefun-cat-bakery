"""Publish the pre-rendered Christmas bakery picture for judging."""

from pathlib import Path


IMAGE_NAME = "entry.png"
JUDGED_IMAGE = Path("/output") / IMAGE_NAME


def source_image() -> Path:
    """Locate the picture relative to this script."""
    return Path(__file__).resolve().with_name(IMAGE_NAME)


def publish_image(source: Path, destination: Path) -> None:
    """Read the complete picture before opening the destination for writing."""
    picture = source.read_bytes()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(picture)
    verify_image(destination, picture)


def verify_image(destination: Path, expected: bytes) -> None:
    """Require every saved byte to match the original PNG."""
    if destination.read_bytes() != expected:
        raise OSError(f"Image verification failed for {destination}")


def main() -> None:
    """Copy the original PNG without decoding or re-encoding it."""
    publish_image(source_image(), JUDGED_IMAGE)


if __name__ == "__main__":
    main()
