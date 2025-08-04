import os
from typing import Tuple
from datetime import datetime

from PIL import ImageGrab, Image


class SnapshotSizeModel:

    def __init__(self) -> None:
        self.offset_left = 17
        self.offset_right = 19
        self.offset_top = 40
        self.offset_bottom = 19

    def start_coordinates(self, pos_x: int, pos_y: int) -> Tuple[int, int]:
        x = pos_x + self.offset_left
        y = pos_y + self.offset_top
        return x, y

    def end_coordinates(
        self,
        width: int,
        height: int,
        pos_x: int,
        pos_y: int
            ) -> Tuple[int, int]:
        x = self.size_calculator(
            width, pos_x, self.offset_left, self.offset_right)
        y = self.size_calculator(
            height, pos_y, self.offset_top, self.offset_bottom)
        return x, y

    def size_calculator(
        self,
        value: int,
        screen_pos: int,
        offset1: int,
        offset2: int
            ) -> int:
        return value + screen_pos + offset1 - offset2


def photograph_snapshot(sx: int, sy: int, ex: int, ey: int) -> Image:
    try:
        image = ImageGrab.grab(bbox=(sx, sy, ex, ey))
        return image
    except Exception as e:
        raise RuntimeError("Failed to capture screenshot") from e


def save_snapshot(image: Image, full_path: str) -> None:
    try:
        if image is not None:
            image.save(full_path, 'PNG')
    except Exception as e:
        raise RuntimeError(f"Failed to save screenshot: {full_path}") from e


def printing_timestamp() -> Tuple[str, str]:
    dt = datetime.now()
    ymd = dt.strftime('%Y%m%d')
    hms = dt.strftime('%H%M%S')
    return ymd, hms


def create_directory(ymd: str) -> str:
    home_directory = os.path.expanduser("~")
    directory = f'{home_directory}\\Pictures\\Oshidori\\{ymd}'
    return directory
