
import tkinter as tk
from tkinter import messagebox
import math

class SnailPathTracer:

    def __init__(self, root):

        self.root = root
        self.root.title("Snail Path Tracer")
        self.root.geometry("950x700")
        self.root.resizable(False, False)

        self.bg_color = "#DFF4FA"
        self.snail_x = 100
        self.snail_y = 100
        self.step = 20
        self.moves = 0
        self.path = [(self.snail_x, self.snail_y)]

        self.snail_size = 18

        self.barriers = [
            (250, 120, 310, 250),
            (450, 300, 520, 430),
            (650, 100, 710, 220),
            (150, 400, 230, 470)
        ]

        self.create_interface()
        self.draw_scene()

    def create_interface(self):

        title = tk.Label(
            self.root,
            text="SNAIL PATH TRACER",
            font=("Arial", 25, "bold"),
            bg=self.bg_color,
            fg="#174C64"
        )

        title.pack(pady=12)

        self.canvas = tk.Canvas(
            self.root,
            width=900,
            height=480,
            bg="#8DD8E8",
            highlightthickness=4,
            highlightbackground="#176B85"
        )

        self.canvas.pack(pady=10)

        control_frame = tk.Frame(
            self.root,
            bg=self.bg_color
        )

        control_frame.pack(pady=5)

        tk.Label(
            control_frame,
            text="Snail Direction Controls",
            font=("Arial", 14, "bold"),
            bg=self.bg_color
        ).grid(row=0, column=0, columnspan=3, pady=5)

        button_style = {
            "font": ("Arial", 12, "bold"),
            "width": 9,
            "bg": "#277E65",
            "fg": "white",
            "activebackground": "#185B49",
            "activeforeground": "white"
        }

        tk.Button(
            control_frame,
            text="UP",
            command=lambda: self.move_snail(0, -1),
            **button_style
        ).grid(row=1, column=1, padx=5, pady=3)

        tk.Button(
            control_frame,
            text="LEFT",
            command=lambda: self.move_snail(-1, 0),
            **button_style
        ).grid(row=2, column=0, padx=5, pady=3)

        tk.Button(
            control_frame,
            text="DOWN",
            command=lambda: self.move_snail(0, 1),
            **button_style
        ).grid(row=2, column=1, padx=5, pady=3)

        tk.Button(
            control_frame,
            text="RIGHT",
            command=lambda: self.move_snail(1, 0),
            **button_style
        ).grid(row=2, column=2, padx=5, pady=3)

        self.reset_button = tk.Button(
            control_frame,
            text="RESET",
            command=self.reset_game,
            font=("Arial", 12, "bold"),
            bg="#D65C4B",
            fg="white",
            width=12
        )

        self.reset_button.grid(
            row=1, column=3,
            rowspan=2,
            padx=20
        )

        self.counter_label = tk.Label(
            self.root,
            text="Total Movements: 0",
            font=("Arial", 14, "bold"),
            bg=self.bg_color,
            fg="#174C64"
        )

        self.counter_label.pack(pady=8)

        self.status_label = tk.Label(
            self.root,
            text="Use the direction buttons to move the snail.",
            font=("Arial", 11),
            bg=self.bg_color,
            fg="#174C64"
        )

        self.status_label.pack(pady=4)

    def draw_scene(self):

        self.canvas.delete("all")

        # Water background
        self.canvas.create_rectangle(
            0, 0, 900, 480,
            fill="#8DD8E8",
            outline=""
        )

        # Water ripples
        for x in range(50, 900, 150):

            self.canvas.create_arc(
                x, 40, x + 80, 65,
                start=0,
                extent=180,
                style="arc",
                outline="#D6F7FA",
                width=2
            )

        # Tank floor
        self.canvas.create_rectangle(
            0, 445, 900, 480,
            fill="#D7B47A",
            outline=""
        )

        # Stones
        for x in range(20, 900, 90):

            self.canvas.create_oval(
                x, 445, x + 35, 465,
                fill="#A28C73",
                outline=""
            )

        # Aquarium barriers
        for x1, y1, x2, y2 in self.barriers:

            self.canvas.create_rectangle(
                x1, y1, x2, y2,
                fill="#806B58",
                outline="#594A3D",
                width=3
            )

            self.canvas.create_text(
                (x1 + x2) / 2,
                y1 - 12,
                text="BARRIER",
                fill="#174C64",
                font=("Arial", 8, "bold")
            )

        # Movement path
        if len(self.path) > 1:

            for i in range(len(self.path) - 1):

                x1, y1 = self.path[i]
                x2, y2 = self.path[i + 1]

                self.canvas.create_line(
                    x1, y1, x2, y2,
                    fill="#F4E45D",
                    width=4
                )

        # Draw snail
        self.draw_snail()

    def draw_snail(self):

        x = self.snail_x
        y = self.snail_y

        # Body
        self.canvas.create_oval(
            x - 25, y + 5,
            x + 27, y + 20,
            fill="#D8B36B",
            outline="#795B35",
            width=2
        )

        # Shell
        self.canvas.create_oval(
            x - 17, y - 20,
            x + 17, y + 13,
            fill="#B86E36",
            outline="#75411F",
            width=3
        )

        # Shell spiral
        self.canvas.create_arc(
            x - 11, y - 14,
            x + 11, y + 8,
            start=30,
            extent=290,
            style="arc",
            outline="#FFE0A0",
            width=3
        )

        # Eye stalks
        self.canvas.create_line(
            x + 15, y + 5,
            x + 22, y - 15,
            fill="#80603B",
            width=3
        )

        self.canvas.create_line(
            x + 24, y + 5,
            x + 30, y - 15,
            fill="#80603B",
            width=3
        )

        # Eyes
        self.canvas.create_oval(
            x + 18, y - 20,
            x + 26, y - 12,
            fill="white",
            outline="#59452D"
        )

        self.canvas.create_oval(
            x + 27, y - 20,
            x + 35, y - 12,
            fill="white",
            outline="#59452D"
        )

        self.canvas.create_oval(
            x + 21, y - 18,
            x + 24, y - 14,
            fill="black"
        )

        self.canvas.create_oval(
            x + 30, y - 18,
            x + 33, y - 14,
            fill="black"
        )

        # Snail label
        self.canvas.create_text(
            x, y + 38,
            text="SNAIL",
            fill="#174C64",
            font=("Arial", 9, "bold")
        )

    def check_collision(self, x, y):

        r = self.snail_size

        # Tank boundaries
        if x - r < 0 or x + r > 900:
            return True

        if y - r < 0 or y + r > 445:
            return True

        # Barrier collision
        for x1, y1, x2, y2 in self.barriers:

            if (
                x + r > x1 and
                x - r < x2 and
                y + r > y1 and
                y - r < y2
            ):
                return True

        return False

    def move_snail(self, dx, dy):

        new_x = self.snail_x + dx * self.step
        new_y = self.snail_y + dy * self.step

        if self.check_collision(new_x, new_y):

            self.status_label.config(
                text="Obstacle detected! Choose another direction.",
                fg="red"
            )

            return

        self.snail_x = new_x
        self.snail_y = new_y

        self.moves += 1

        self.path.append(
            (self.snail_x, self.snail_y)
        )

        self.counter_label.config(
            text=f"Total Movements: {self.moves}"
        )

        self.status_label.config(
            text="Snail is moving successfully!",
            fg="#277E65"
        )

        self.draw_scene()

    def reset_game(self):

        self.snail_x = 100
        self.snail_y = 100

        self.moves = 0

        self.path = [
            (self.snail_x, self.snail_y)
        ]

        self.counter_label.config(
            text="Total Movements: 0"
        )

        self.status_label.config(
            text="Simulation reset. Start moving the snail!",
            fg="#174C64"
        )

        self.draw_scene()


if __name__ == "__main__":

    root = tk.Tk()

    app = SnailPathTracer(root)

    root.mainloop()
