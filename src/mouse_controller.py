import os
import subprocess


class MouseController:

    def __init__(self):
        # Socket usado pelo ydotoold
        self.socket = "/run/user/1000/.ydotool_socket"

    def _run(self, args):
        # Define qual socket o ydotool deve usar
        env = os.environ.copy()
        env["YDOTOOL_SOCKET"] = self.socket

        # Executa o comando
        subprocess.run(
            args,
            env=env,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )

    def move(self, dx, dy):
        # Ignora movimentos muito pequenos
        if abs(dx) < 2:
            dx = 0

        if abs(dy) < 2:
            dy = 0

        # Não envia movimento se não houver alteração
        if dx == 0 and dy == 0:
            return

        # Move o mouse de forma relativa
        self._run([
            "ydotool",
            "mousemove",
            "-x", str(int(dx)),
            "-y", str(int(dy))
        ])

    def left_click(self):
        # Clique esquerdo
        self._run([
            "ydotool",
            "click",
            "0xC0"
        ])

    def right_click(self):
        # Clique direito
        self._run([
            "ydotool",
            "click",
            "0xC1"
        ])