from typing import Tuple

from model import SnapshotSizeModel
from model import ShapShootModel


class Controller:

    def __init__(self) -> None:
        self.ssm_model = SnapshotSizeModel()
        self.snp_model = ShapShootModel()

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
        print(sx, sy, ex, ey)
        self.snp_model(sx, sy, ex, ey)
