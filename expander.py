"""
Binary File Expander
Author: Ehsan Maleki Moghaddam
"""

import os
import sys

__author__ = "Ehsan Maleki Moghaddam"
__version__ = "1.0.0"


def grow_binary(path: str, size_mb: int) -> None:
    """
    Append zero-padding to a binary file until it reaches the target size.

    Args:
        path (str): Path to the target binary file.
        size_mb (int): Desired final size in megabytes.
    """
    target_bytes = size_mb * 1024 * 1024

    if not os.path.exists(path):
        with open(path, "wb") as fp:
            fp.write(b"")

    chunk_size = 1024 * 1024  # 1 MB blocks
    zero_block = b"\x00" * chunk_size

    with open(path, "ab") as fp:
        while os.path.getsize(path) < target_bytes:
            remaining = target_bytes - os.path.getsize(path)
            fp.write(zero_block[:remaining])

    print(f"[OK] {path} -> {size_mb} MB")


if __name__ == "__main__":
    # Ehsan Maleki Moghaddam
    target_file = "rustamob.exe"
    target_size = 100  # MB — change this value as needed

    grow_binary(target_file, target_size)