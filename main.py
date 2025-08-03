from control import Controller
from view import CameraView


if __name__ == '__main__':
    app = CameraView(Controller())
    app.mainloop()
