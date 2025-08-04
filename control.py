import os
from typing import Tuple

from model import SnapshotSizeModel
from model import photograph_snapshot, printing_timestamp
from model import save_snapshot, create_directory


class Controller:

    def __init__(self) -> None:
        self.ssm_model = SnapshotSizeModel()

    def calculate_snapshot_size(
        self,
        width: int,
        height: int,
        x_position: int,
        y_position: int
            ) -> Tuple[int, int]:
        return self.ssm_model(width, height, x_position, y_position)

    def snapshoote(
        self,
        window_width: int,
        window_height: int,
        screen_x_pos: int,
        screen_y_pos: int
            ) -> None:
        sx, sy = self.ssm_model.start_coordinates(screen_x_pos, screen_y_pos)
        ex, ey = self.ssm_model.end_coordinates(
            window_width, window_height, screen_x_pos, screen_y_pos)

        ymd, hms = printing_timestamp()
        filename = f'Screenshot_{ymd}_{hms}.png'

        image = photograph_snapshot(sx, sy, ex, ey)
        save_directory = create_directory(ymd)

        if not os.path.exists(save_directory):
            os.makedirs(save_directory)

        full_path = os.path.join(save_directory, filename)
        save_snapshot(image, f'{full_path}.png')
