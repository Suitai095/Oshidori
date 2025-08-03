from typing import Tuple
from datetime import datetime

from PIL import ImageGrab

import publics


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


class ShapShootModel:

    def __call__(self, sx: int, sy: int, ex: int, ey: int) -> None:
        prism = ImageGrab.grab(bbox=(sx, sy, ex, ey))

        timestamp = publics.print_timestamp()

        prism.save(f'Screenshot_{timestamp}.png', 'PNG')


# Definication of Functions.
def print_ymd() -> str:
    dt = datetime.now()
    return dt.strftime('%Y%m%d')


def print_hms() -> str:
    dt = datetime.now()
    return dt.strftime('%H%M%S')
