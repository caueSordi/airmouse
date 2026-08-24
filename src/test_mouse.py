from mouse_controller import MouseController

import time


def main():

    mouse = MouseController()

    print("Testing mouse controller...")

    mouse.move(500, 500)

    time.sleep(1)

    mouse.move(1000, 500)

    time.sleep(1)

    mouse.move(1000, 800)

    time.sleep(1)

    mouse.move(500, 800)

    time.sleep(1)

    mouse.move(500, 500)

    print("Test finished!")


if __name__ == "__main__":
    main()