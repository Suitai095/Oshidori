from typing import Tuple

import tkinter as tk
import customtkinter as ctk

from control import Controller


class CameraView(ctk.CTk):

    def __init__(self, controller: Controller):
        super().__init__()
        self.controller = controller

        self.title("")
        self.wm_attributes("-topmost", True)
        self.screen_width, self.screen_height = self.screen_info()
        self.geometry("640x480")

        ctk.set_appearance_mode('dark')
        ctk.set_default_color_theme("blue")

        self.create_frame(*self.screen_info())
        self.bind('<Control-space>', self.snapshoot)

    def create_frame(self, width: int, height: int) -> None:
        self.wm_attributes("-transparentcolor", "white")
        self.frame = tk.Frame(
            self,
            background="white",
            width=width,
            height=height)
        self.frame.pack(expand=False, padx=10, pady=10)

    def snapshoot(self, event: None) -> None:
        self.update()
        window_width, window_height = self.camera_size()
        screen_width, screen_height = self.window_position()
        self.controller.snapshoote(
            window_width,
            window_height,
            screen_width,
            screen_height)

    def screen_info(self) -> Tuple[int, int]:
        width = self.winfo_screenwidth()
        height = self.winfo_screenheight()
        return width, height

    def window_position(self) -> Tuple[int, int]:
        width = self.winfo_x()
        height = self.winfo_y()
        return width, height

    def camera_size(self) -> Tuple[int, int]:
        width = self.winfo_width()
        height = self.winfo_height()
        return width, height
