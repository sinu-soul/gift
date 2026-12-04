import math
import re
import time
import turtle
import random
import subprocess
import os
import sys

def _resolve_audio_path(sound_file: str) -> str:
    """Resolves an audio file path across PyInstaller bundle, cwd, and script dir."""
    if not sound_file:
        return ""
    if hasattr(sys, "_MEIPASS"):
        bundled = os.path.join(sys._MEIPASS, sound_file)
        if os.path.exists(bundled):
            return bundled
    if os.path.isabs(sound_file) and os.path.exists(sound_file):
        return sound_file
    if os.path.exists(sound_file):
        return os.path.abspath(sound_file)
    script_dir = os.path.dirname(os.path.abspath(__file__))
    candidate = os.path.join(script_dir, sound_file)
    return candidate if os.path.exists(candidate) else ""


def play_birthday_song(sound_file: str = "happy_birthday.mp3") -> None:
    """Starts the birthday song when the heart phase begins; safe fallback if missing."""
    resolved = _resolve_audio_path(sound_file)
    if not resolved:
        print(f"[Audio] Birthday song not found: {sound_file}")
        return

    try:
        import pygame

        if not pygame.mixer.get_init():
            pygame.mixer.init()
        pygame.mixer.music.stop()
        pygame.mixer.music.unload()
        pygame.mixer.music.load(resolved)
        pygame.mixer.music.play()
        return
    except Exception as e:
        print(f"[Audio] pygame fallback error: {e}")

    for cmd in (
        ["ffplay", "-nodisp", "-autoexit", "-loglevel", "quiet", resolved],
        ["paplay", resolved],
        ["aplay", resolved],
    ):
        try:
            subprocess.Popen(
                cmd,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            return
        except FileNotFoundError:
            continue

def _pick_script_font(screen: turtle._Screen) -> str:
    """Picks a clean script/calligraphy/italic serif font available on the system."""
    try:
        import tkinter as tk
        import tkinter.font as tkfont

        available = set(tkfont.families(root=screen._root))
        for candidate in (
            "URW Chancery L",
            "Dancing Script",
            "Brush Script MT",
            "Segoe Script",
            "Lucida Handwriting",
            "DejaVu Serif",
            "Liberation Serif",
            "Georgia",
            "Times New Roman",
        ):
            if candidate in available:
                return candidate
    except Exception:
        pass
    return "Georgia"


def draw_shiny_text(
    text: str = "Happy birthday sro ",
    center_x: float = 0.0,
    y_pos: float = -280.0,
    font_size: int = 28,
    type_delay: float = 0.065,
) -> None:
    """Types text centered under the heart with a glowing white cursor & trail."""
    screen = turtle.Screen()
    font_family = _pick_script_font(screen)

    # Permanent pure-red text layer (matches the heart)
    text_pen = turtle.Turtle()
    text_pen.hideturtle()
    text_pen.speed(0)
    text_pen.penup()
    text_pen.color("#FF0000")

    # White highlight + typewriter cursor layer
    trail_pen = turtle.Turtle()
    trail_pen.hideturtle()
    trail_pen.speed(0)
    trail_pen.penup()

    # Estimate cursor X just ahead of the growing centered text
    approx_char_w = font_size * 0.48
    total_w = len(text) * approx_char_w

    typed = ""
    for ch in text:
        typed += ch
        cur_w = len(typed) * approx_char_w
        cursor_x = center_x - (total_w / 2.0) + cur_w + 4.0

        # 1. Draw the typed string so far in pure red, centered under the heart
        text_pen.clear()
        text_pen.goto(center_x, y_pos)
        text_pen.write(
            typed,
            align="center",
            font=(font_family, font_size, "bold italic"),
        )

        # 2. Bright white flash + vertical caret right at the active typing tip
        trail_pen.clear()
        trail_pen.goto(cursor_x, y_pos)
        trail_pen.color("#FFFFFF")
        trail_pen.write("|", align="left", font=(font_family, font_size + 4, "bold"))

        # Soft white/pink halo dot near the active tip
        trail_pen.goto(cursor_x + 3.0, y_pos + font_size * 0.45)
        trail_pen.dot(10, "#FFFFFF")
        trail_pen.goto(cursor_x - 6.0, y_pos + font_size * 0.45)
        trail_pen.dot(6, "#FF99AA")

        screen.update()
        time.sleep(type_delay * 0.55)

        # 3. Dim the trail slightly before moving to the next character
        trail_pen.clear()
        trail_pen.goto(cursor_x, y_pos)
        trail_pen.color("#FF99AA")
        trail_pen.write("|", align="left", font=(font_family, font_size + 2, "italic"))
        trail_pen.goto(cursor_x + 2.0, y_pos + font_size * 0.45)
        trail_pen.dot(5, "#FF758F")

        screen.update()
        time.sleep(type_delay * 0.45)

    # Remove cursor/trail at the end so only clean red script text remains
    trail_pen.clear()
    screen.update()

def play_firework_sound(sound_file: str = "fireworks.wav") -> None:
    """Plays a local sound file non-blockingly if available; safe fallback if missing."""
    resolved = _resolve_audio_path(sound_file)
    if not resolved:
        print(f"[Audio] Firework sound not found: {sound_file}")
        return

    try:
        import pygame

        if not pygame.mixer.get_init():
            pygame.mixer.init()
        pygame.mixer.music.load(resolved)
        pygame.mixer.music.play()
        return
    except Exception as e:
        print(f"[Audio] pygame fallback error: {e}")

    for cmd in (
        ["paplay", resolved],
        ["aplay", resolved],
        ["ffplay", "-nodisp", "-autoexit", "-loglevel", "quiet", resolved],
    ):
        try:
            subprocess.Popen(
                cmd,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            return
        except FileNotFoundError:
            continue

def play_fireworks_intro(
    screen: turtle._Screen,
    waves: int = 20,
    simultaneous_launches: int = 4,
    sound_file: str = "dragon-studio-fireworks-07-419025_O5mpGkOF.mp3",
    birthday_song: str = "happy_birthday.mp3",
) -> None:
    """Launches multiple fireworks with a slightly slower pace to match audio."""
    fx_pen = turtle.Turtle()
    fx_pen.hideturtle()
    fx_pen.speed(0)
    fx_pen.penup()

    vibrant_palettes = [
        ["#FF0055", "#FF5E00", "#FFD700", "#FFFFFF"],
        ["#00F5D4", "#00BBF9", "#7000FF", "#FFFFFF"],
        ["#FF007F", "#7B2CBF", "#E0AAFF", "#00F5D4"],
        ["#52B788", "#74C69D", "#FFD166", "#FFFFFF"],
    ]

    # Start the soundtrack once at the beginning of the intro
    play_firework_sound(sound_file)

    for wave in range(waves):
        rockets = []
        for i in range(simultaneous_launches):
            start_x = -320 + (640 / max(1, simultaneous_launches - 1)) * i + random.randint(-20, 20)
            burst_y = random.randint(80, 240)
            palette = vibrant_palettes[i % len(vibrant_palettes)]
            rockets.append({
                "x": start_x,
                "target_y": burst_y,
                "palette": palette,
            })

        # 1. Rise phase (slower climb)
        rise_steps = 18
        for step in range(1, rise_steps + 1):
            fx_pen.clear()
            for r in rockets:
                cur_y = -350 + (r["target_y"] + 350) * (step / rise_steps)
                fx_pen.goto(r["x"], cur_y)
                fx_pen.dot(7, "#FFFFFF")
                fx_pen.goto(r["x"], cur_y - 12)
                fx_pen.dot(4, "#FFD166")
            screen.update()
            time.sleep(0.065)  # increase this to slow the rocket rise

        # 2. Build sparks
        all_sparks = []
        for r in rockets:
            sparks_per_burst = 42
            for _ in range(sparks_per_burst):
                angle = random.uniform(0, 2 * math.pi)
                speed = random.uniform(3.0, 9.5)
                color = random.choice(r["palette"])
                all_sparks.append({
                    "x": float(r["x"]),
                    "y": float(r["target_y"]),
                    "vx": math.cos(angle) * speed,
                    "vy": math.sin(angle) * speed,
                    "color": color,
                })

        # 3. Burst explosion phase (slower expansion/fade)
        total_frames = 12
        for frame in range(1, total_frames + 1):
            fx_pen.clear()
            gravity = 0.16 * frame
            drag = 0.96 ** frame

            for s in all_sparks:
                sx = s["x"] + s["vx"] * frame * drag
                sy = s["y"] + s["vy"] * frame * drag - 0.5 * gravity * frame

                dot_size = max(2, int(8 * (1 - frame / total_frames)))

                fx_pen.goto(sx, sy)
                fx_pen.dot(dot_size, s["color"])
                if dot_size >= 5:
                    fx_pen.dot(dot_size - 3, "#FFFFFF")

            screen.update()
            time.sleep(0.03)  # increase this to slow the spark burst

        # Brief pause between waves so pops/cracks feel spaced out
        time.sleep(0.06)

    fx_pen.clear()
    screen.bgcolor("black")
    screen.update()
    play_birthday_song(birthday_song)
    time.sleep(0.2)











screen = turtle.Screen()
screen.bgcolor("black")
def theta(u: float) -> float:
    return 1.0 if u >= 0.0 else 0.0


def sgn(u: float) -> float:
    if u > 0.0:
        return 1.0
    if u < 0.0:
        return -1.0
    return 0.0


def math_to_python_expr(expr: str) -> str:
    expr = re.sub(r"^[xy]\(t\)\s*=\s*", "", expr.strip())
    expr = expr.replace("−", "-")
    expr = re.sub(r"\s+", " ", expr)

    expr = expr.replace("π", "math.pi")
    expr = expr.replace("θ", "theta")

    expr = re.sub(r"(\d)\s+([a-zA-Z_(])", r"\1 * \2", expr)
    expr = re.sub(r"\)\s*([0-9a-zA-Z_(])", r") * \1", expr)
    expr = re.sub(r"\bt\s+\)", "t)", expr)
    expr = re.sub(r"\bt\s+([a-zA-Z_(])", r"t * \1", expr)
    expr = re.sub(r"\b(sin|sqrt|theta|sgn)\s+\(", r"\1(", expr)

    expr = re.sub(r"\b(sin|sqrt)\(", r"math.\1(", expr)
    return expr


X_RAW = r"""
x(t) = ((-33/2 sin(11/7 - 7 t) - 29/5 sin(3/2 - 6 t) - 42/5 sin(11/7 - 5 t) - 2442/5 sin(11/7 - t) + 1073/5 sin(2 t + 11/7) + 434/11 sin(3 t + 8/5) + 273/4 sin(4 t + 8/5) + 22/5 sin(8 t + 11/7) + 19/5 sin(9 t + 13/8) + 90/13 sin(10 t + 8/5) + 5/4 sin(11 t + 11/7) - 2019/10) θ(59 π - t) θ(t - 55 π) + (-18/5 sin(14/9 - 11 t) - 51/7 sin(11/7 - 10 t) - 49/9 sin(11/7 - 9 t) - 7/3 sin(14/9 - 6 t) - 85/3 sin(11/7 - 5 t) - 50/3 sin(11/7 - 4 t) - 1819/7 sin(11/7 - t) + 1733/8 sin(2 t + 11/7) + 170/3 sin(3 t + 8/5) + 2/3 sin(7 t + 9/5) + 1/6 sin(8 t + 2/3) + 2404/7) θ(55 π - t) θ(t - 51 π) + (-6/7 sin(11/7 - 10 t) - 3 sin(11/7 - 9 t) - 79/6 sin(11/7 - 6 t) - 2969/8 sin(11/7 - t) + 191/6 sin(2 t + 33/7) + 152/7 sin(3 t + 33/7) + 107/5 sin(4 t + 33/7) + 13/8 sin(5 t + 11/7) + 2/7 sin(7 t + 23/5) + 22/5 sin(8 t + 33/7) + 13/4 sin(11 t + 33/7) + 3085/6) θ(51 π - t) θ(t - 47 π) + (-7/4 sin(3/2 - 10 t) - 37/8 sin(3/2 - 9 t) - 373/9 sin(11/7 - 4 t) - 267/4 sin(11/7 - 2 t) - 3133/7 sin(11/7 - t) + 541/5 sin(3 t + 8/5) + 820/11 sin(5 t + 8/5) + 47/6 sin(6 t + 12/7) + 35/3 sin(7 t + 8/5) + 10/3 sin(8 t + 12/7) + 5/11 sin(11 t + 1) + 942) θ(47 π - t) θ(t - 43 π) + (-49/11 sin(11/7 - 24 t) - 35/8 sin(3/2 - 22 t) - 29/4 sin(3/2 - 18 t) - 40/9 sin(4/3 - 17 t) - 13/3 sin(11/7 - 14 t) - 94/7 sin(13/9 - 13 t) - 141/4 sin(3/2 - 12 t) - 31/16 sin(16/11 - 11 t) - 792/5 sin(14/9 - 8 t) - 17/7 sin(3/5 - 7 t) - 239/3 sin(14/9 - 6 t) - 734/5 sin(11/7 - 5 t) - 535/7 sin(14/9 - 4 t) - 473/6 sin(11/7 - 3 t) - 219/8 sin(11/7 - 2 t) + 89 sin(t + 33/7) + 1861/19 sin(9 t + 8/5) + 603/10 sin(10 t + 13/8) + 83/8 sin(15 t + 5/3) + 13/4 sin(16 t + 14/3) + 31/8 sin(19 t + 8/5) + 26/7 sin(20 t + 14/3) + 14/15 sin(21 t + 7/6) + 3/4 sin(23 t + 5/4) + 9944/13) θ(43 π - t) θ(t - 39 π) + (-104/3 sin(4/7 - t) + 2 sin(2 t + 20/7) + 1629/2) θ(39 π - t) θ(t - 35 π) + (-19/5 sin(5/9 - 2 t) - 349/8 sin(2/5 - t) + 5581/4) θ(35 π - t) θ(t - 31 π) + (-760/9 sin(5/6 - t) + 12/13 sin(2 t + 49/16) + 1377/7) θ(31 π - t) θ(t - 27 π) + (-9 sin(1/8 - 2 t) - 827/9 sin(2/5 - t) + 75/8 sin(3 t + 25/12) - 3133/12) θ(27 π - t) θ(t - 23 π) + (41 sin(t + 2/7) + 26/7 sin(2 t + 19/18) + 9/2 sin(3 t + 1/2) + 11/5 sin(4 t + 25/8) - 4065/7) θ(23 π - t) θ(t - 19 π) + (-17/6 sin(1/15 - 2 t) - 276/5 sin(5/4 - t) + 2764/5) θ(19 π - t) θ(t - 15 π) + ((1234 sin(t))/7 + 43/7 sin(2 t + 14/3) + 54/7 sin(3 t + 23/9) + 44/7 sin(4 t + 5/4) + 3721/5) θ(15 π - t) θ(t - 11 π) + (-14/3 sin(7/8 - 53 t) - 7 sin(5/4 - 52 t) - 6 sin(10/7 - 45 t) - 9/10 sin(7/13 - 43 t) - 62/9 sin(1/6 - 37 t) - 151/9 sin(1/2 - 33 t) - 22/5 sin(3/2 - 31 t) - 38/11 sin(14/9 - 30 t) - 21/2 sin(11/10 - 27 t) - 44/5 sin(9/8 - 25 t) - 201/8 sin(6/5 - 24 t) - 12 sin(3/4 - 21 t) - 404/13 sin(11/7 - 18 t) - 375/7 sin(1/2 - 13 t) - 65 sin(4/3 - 8 t) - 262/3 sin(2/3 - 5 t) + 41/9 sin(26 t) + 2406/5 sin(t + 31/7) + 2743/8 sin(2 t + 11/9) + 1248/7 sin(3 t + 3/5) + 861/10 sin(4 t + 4/5) + 197/6 sin(6 t + 3/4) + 918/11 sin(7 t + 30/7) + 233/3 sin(9 t + 7/2) + 126/5 sin(10 t + 18/5) + 397/9 sin(11 t + 2/7) + 391/8 sin(12 t + 1/15) + 211/7 sin(14 t + 22/7) + 1037/14 sin(15 t + 13/5) + 239/8 sin(16 t + 19/8) + 209/4 sin(17 t + 2) + 5/6 sin(19 t + 25/9) + 207/7 sin(20 t + 11/6) + 137/8 sin(22 t + 13/6) + 38/5 sin(23 t + 75/19) + 121/9 sin(28 t + 15/7) + 73/7 sin(29 t + 19/8) + 51/10 sin(32 t + 8/5) + 11/5 sin(34 t + 31/10) + 13 sin(35 t + 27/8) + 52/5 sin(36 t + 101/25) + 6 sin(38 t + 11/5) + 125/14 sin(39 t + 3) + 27/7 sin(40 t + 2/5) + 55/4 sin(41 t + 87/22) + 39/7 sin(42 t + 3/4) + 31/4 sin(44 t + 1/2) + 51/8 sin(46 t + 93/23) + 29/14 sin(47 t + 4) + 49/9 sin(48 t + 26/9) + 7/5 sin(49 t + 22/5) + 29/5 sin(50 t + 29/10) + 70/9 sin(51 t + 46/15) + 14/5 sin(54 t + 3/4) - 2201/5) θ(11 π - t) θ(t - 7 π) + (-103/34 sin(10/11 - 21 t) - 7/4 sin(2/5 - 17 t) - 104/15 sin(1/10 - 15 t) - 20/3 sin(1/4 - 10 t) - 593/5 sin(1/3 - 4 t) - 239/3 sin(16/17 - 2 t) + 2113/7 sin(t + 10/7) + 151/4 sin(3 t + 8/7) + 183/4 sin(5 t + 4/3) + 52/3 sin(6 t + 11/5) + 115/7 sin(7 t + 28/9) + 94/11 sin(8 t + 19/5) + 280/13 sin(9 t + 68/23) + 29/6 sin(11 t + 1/2) + 59/9 sin(12 t + 19/7) + 47/7 sin(13 t + 12/5) + 41/6 sin(14 t + 4/5) + 28/5 sin(16 t + 3/7) + 9/7 sin(18 t + 1/2) + 9/5 sin(19 t + 7/2) + 44/15 sin(20 t + 30/7) + 5/3 sin(22 t + 9/5) - 9793/9) θ(7 π - t) θ(t - 3 π) + (-8/5 sin(2/3 - 41 t) - 4/3 sin(2/7 - 39 t) - 11/6 sin(17/11 - 35 t) - 53/7 sin(14/13 - 23 t) - 144/7 sin(3/7 - 11 t) - 97/5 sin(3/2 - 8 t) - 158/3 sin(5/6 - 7 t) - 503/12 sin(5/7 - 4 t) - 221/3 sin(11/10 - 3 t) + 6521/5 sin(t + 33/32) + 3023/6 sin(2 t + 12/5) + 325/7 sin(5 t + 17/5) + 307/11 sin(6 t + 19/7) + 614/15 sin(9 t + 23/6) + 67/4 sin(10 t + 19/9) + 110/3 sin(12 t + 49/12) + 105/4 sin(13 t + 31/9) + 15 sin(14 t + 30/7) + 324/11 sin(15 t + 17/5) + 31/3 sin(16 t + 26/7) + 59/3 sin(17 t + 37/12) + 77/5 sin(18 t + 3/2) + 15/2 sin(19 t + 11/5) + 209/14 sin(20 t + 4/9) + 55/9 sin(21 t + 23/6) + 39/4 sin(22 t + 10/7) + 137/13 sin(24 t + 9/5) + 19/3 sin(25 t + 1/22) + 3/2 sin(26 t + 9/2) + 73/24 sin(27 t + 16/9) + 15/8 sin(28 t + 4/3) + 9/2 sin(29 t + 23/6) + 143/18 sin(30 t + 2) + 43/14 sin(31 t + 14/13) + 5/4 sin(32 t + 4/5) + 3/4 sin(33 t + 2/3) + 13/8 sin(34 t + 5/4) + 34/33 sin(36 t + 21/10) + 5/8 sin(37 t + 13/5) + 5/3 sin(38 t + 9/7) + 11/8 sin(40 t + 1) + 39/38 sin(42 t + 16/7) + 16/7 sin(43 t + 10/9) - 71/3) θ(3 π - t) θ(t + π)) θ(sqrt(sgn(sin(t/2))))
"""

Y_RAW = r"""
y(t) = ((-24/5 sin(11/7 - 10 t) - 17/5 sin(3/2 - 9 t) - 143/6 sin(11/7 - 8 t) - 87/4 sin(11/7 - 6 t) - 275/23 sin(14/9 - 4 t) - 394/3 sin(11/7 - 3 t) - 1563/10 sin(11/7 - 2 t) - 865/27 sin(11/7 - t) + 647/34 sin(5 t + 8/5) + 2/7 sin(7 t + 4/7) + 13/5 sin(11 t + 8/5) + 545) θ(59 π - t) θ(t - 55 π) + (-77/6 sin(11/7 - 10 t) - 49/24 sin(10/7 - 9 t) - 277/8 sin(11/7 - 6 t) - 73/7 sin(14/9 - 5 t) - 2385/7 sin(11/7 - 2 t) - 1005/7 sin(11/7 - t) + 230/7 sin(3 t + 11/7) + 175/6 sin(4 t + 33/7) + 12/7 sin(7 t + 3/2) + 104/11 sin(8 t + 33/7) + 7/4 sin(11 t + 13/8) + 2691/2) θ(55 π - t) θ(t - 51 π) + (-94/11 sin(11/7 - 6 t) - 68/3 sin(11/7 - 4 t) - 116/5 sin(11/7 - 2 t) + 98/3 sin(t + 33/7) + 306/7 sin(3 t + 11/7) + 107/7 sin(5 t + 11/7) + 46/7 sin(7 t + 11/7) + 53/13 sin(8 t + 33/7) + 27/14 sin(9 t + 11/7) + 1/9 sin(11 t + 8/5) + 3367/4) θ(51 π - t) θ(t - 47 π) + (-70/23 sin(7/5 - 11 t) - 23/4 sin(17/11 - 10 t) - 75/7 sin(17/11 - 8 t) - 31/8 sin(10/7 - 7 t) - 122/7 sin(3/2 - 5 t) - 329/3 sin(14/9 - 4 t) - 390/11 sin(20/13 - 3 t) - 753/7 sin(11/7 - 2 t) + 385/3 sin(t + 11/7) + 61/3 sin(6 t + 8/5) + 57/7 sin(9 t + 8/5) + 6733/12) θ(47 π - t) θ(t - 43 π) + (-17/7 sin(3/2 - 17 t) - 57/4 sin(19/13 - 12 t) - 244/9 sin(3/2 - 11 t) - 449/7 sin(11/7 - 7 t) - 611/11 sin(11/7 - 5 t) - 1581/14 sin(11/7 - 3 t) - 341/5 sin(11/7 - t) + 223/16 sin(2 t + 11/7) + 144/7 sin(4 t + 11/7) + 410/3 sin(6 t + 8/5) + 4537/42 sin(8 t + 8/5) + 874/7 sin(9 t + 8/5) + 118/7 sin(10 t + 33/7) + 52/5 sin(13 t + 5/3) + 343/18 sin(14 t + 5/3) + 11/7 sin(15 t + 2) + 19/6 sin(16 t + 13/9) + 23/9 sin(18 t + 7/4) + 175/22 sin(19 t + 12/7) + 38/7 sin(20 t + 8/5) + 4/3 sin(21 t + 23/5) + 39/8 sin(22 t + 13/8) + 2/5 sin(23 t + 33/8) + 1/5 sin(24 t + 5/7) - 965/2) θ(43 π - t) θ(t - 39 π) + (45 sin(t + 41/9) + 13/9 sin(2 t + 20/19) + 4066/5) θ(39 π - t) θ(t - 35 π) + (-26/9 sin(1 - 2 t) - 307/5 sin(5/4 - t) + 1475/3) θ(35 π - t) θ(t - 31 π) + (616/5 sin(t + 9/2) + 5/7 sin(2 t + 14/3) + 7504/5) θ(31 π - t) θ(t - 27 π) + (-325/6 sin(3/2 - t) + 20/3 sin(2 t + 18/5) + 17/3 sin(3 t + 5/7) + 9325/9) θ(27 π - t) θ(t - 23 π) + (-7 sin(3/4 - 3 t) - 558/7 sin(9/7 - t) + 39/19 sin(2 t + 2) + 7/4 sin(4 t + 14/5) + 11717/18) θ(23 π - t) θ(t - 19 π) + (329/4 sin(t + 21/5) + 13/6 sin(2 t + 9/4) + 10651/15) θ(19 π - t) θ(t - 15 π) + (-26/3 sin(2/7 - 2 t) - 989/7 sin(4/3 - t) + 28/3 sin(3 t + 6/5) + 3/4 sin(4 t + 24/7) - 2177/5) θ(15 π - t) θ(t - 11 π) + (-15/7 sin(1/2 - 54 t) - 29/8 sin(1/6 - 52 t) - 35/6 sin(14/9 - 45 t) - 5/4 sin(15/16 - 43 t) - 69/8 sin(1 - 39 t) - 23/5 sin(13/12 - 37 t) - 29/6 sin(10/11 - 34 t) - 117/5 sin(10/7 - 30 t) - 222/13 sin(13/9 - 25 t) - 67/2 sin(17/11 - 22 t) - 146/3 sin(5/4 - 18 t) - 268/5 sin(6/11 - 14 t) - 337/12 sin(4/3 - 10 t) - 131 sin(5/6 - 8 t) + 2689/3 sin(t + 3) + 235/8 sin(2 t + 11/7) + 145/2 sin(3 t + 1/5) + 552/5 sin(4 t + 23/5) + 921/7 sin(5 t + 5/6) + 220/7 sin(6 t + 9/2) + 575/16 sin(7 t + 38/37) + 1001/40 sin(9 t + 7/9) + 342/7 sin(11 t + 3/4) + 115/4 sin(12 t + 23/5) + 43 sin(13 t + 17/6) + 112/3 sin(15 t + 17/5) + 799/19 sin(16 t + 19/10) + 305/8 sin(17 t + 23/7) + 286/7 sin(19 t + 21/8) + 1513/28 sin(20 t + 3) + 77/4 sin(21 t + 17/4) + 301/15 sin(23 t + 28/11) + 121/7 sin(24 t + 7/4) + 66/7 sin(26 t + 16/5) + 43/3 sin(27 t + 18/5) + 35/4 sin(28 t + 38/11) + 109/12 sin(29 t + 23/8) + 39/7 sin(31 t + 19/6) + 8 sin(32 t + 16/5) + 7/4 sin(33 t + 7/3) + 32/9 sin(35 t + 19/5) + 3 sin(36 t + 28/27) + 17/4 sin(38 t + 9/5) + 29/6 sin(40 t + 4/7) + 31/8 sin(41 t + 19/6) + 38/7 sin(42 t + 1/3) + 47/12 sin(44 t + 5/3) + 26/9 sin(46 t + 27/7) + 45/7 sin(47 t + 13/10) + 23/12 sin(48 t + 24/7) + 38/5 sin(49 t + 22/7) + 19/5 sin(50 t + 9/7) + 5/2 sin(51 t + 31/7) + 36/7 sin(53 t + 8/3) - 3366/5) θ(11 π - t) θ(t - 7 π) + (-4/5 sin(4/5 - 21 t) - 8/5 sin(1/4 - 20 t) - 2 sin(5/4 - 15 t) + 1662/5 sin(t + 34/9) + 197/5 sin(2 t + 8/3) + 364/11 sin(3 t + 3) + 212/3 sin(4 t + 14/3) + 388/9 sin(5 t + 2) + 43 sin(6 t + 29/14) + 71/5 sin(7 t + 1/4) + 165/7 sin(8 t + 3/8) + 153/11 sin(9 t + 25/6) + 94/9 sin(10 t + 3/2) + 37/4 sin(11 t + 32/11) + 30/7 sin(12 t + 2/3) + 53/10 sin(13 t + 41/9) + 9/5 sin(14 t + 19/5) + 31/8 sin(16 t + 10/7) + 13/4 sin(17 t + 31/7) + 31/16 sin(18 t + 4/7) + sin(19 t + 3/2) + 7/5 sin(22 t + 23/8) - 5601/8) θ(7 π - t) θ(t - 3 π) + (-2/7 sin(5/4 - 42 t) - 35/12 sin(3/4 - 38 t) - 6/5 sin(3/8 - 36 t) - 25/13 sin(46/45 - 32 t) - 19/8 sin(2/7 - 30 t) - 23/3 sin(5/8 - 24 t) - 65/6 sin(5/11 - 22 t) - 34/5 sin(4/5 - 19 t) - 16 sin(7/6 - 13 t) - 330/7 sin(1/4 - 10 t) - 10765/7 sin(1/8 - t) + 6479/18 sin(2 t + 8/7) + 1300/7 sin(3 t + 59/15) + 598/9 sin(4 t + 17/8) + 413/4 sin(5 t + 6/7) + 187/5 sin(6 t + 14/3) + 534/11 sin(7 t + 14/5) + 185/6 sin(8 t + 13/7) + 371/9 sin(9 t + 12/7) + 431/10 sin(11 t + 23/5) + 121/7 sin(12 t + 18/7) + 107/3 sin(14 t + 14/5) + 174/5 sin(15 t + 7/6) + 19/5 sin(16 t + 41/9) + 160/11 sin(17 t + 12/7) + 16/3 sin(18 t + 4/3) + 45/4 sin(20 t + 39/11) + 75/4 sin(21 t + 6/5) + 34/33 sin(23 t + 7/5) + 61/12 sin(25 t + 40/9) + 39/5 sin(26 t + 145/36) + 190/27 sin(27 t + 21/8) + 2 sin(28 t + 3/4) + 3/2 sin(29 t + 8/7) + 8/5 sin(31 t + 17/11) + 21/5 sin(33 t + 5/2) + 38/7 sin(34 t + 11/9) + 23/7 sin(35 t + 1/4) + 24/7 sin(37 t + 9/10) + 15/8 sin(39 t + 13/4) + 13/5 sin(40 t + 18/17) + 17/11 sin(41 t + 2/5) + 23/11 sin(43 t + 1/8) + 57/8) θ(3 π - t) θ(t + π)) θ(sqrt(sgn(sin(t/2))))
"""

x_code = compile(math_to_python_expr(X_RAW), "<x_expr>", "eval")
y_code = compile(math_to_python_expr(Y_RAW), "<y_expr>", "eval")


def eval_xy(t_val: float) -> tuple[float, float]:
    ns = {"t": t_val, "math": math, "theta": theta, "sgn": sgn}
    return eval(x_code, {"__builtins__": {}}, ns), eval(y_code, {"__builtins__": {}}, ns)


def draw_heart_red_with_white_trail(
    scale: float = 0.05,
    steps_per_pi: int = 240,
    delay_sec: float = 0.035,
    update_every_n_steps: int = 5,
    trail_points: int = 12,
    y_offset: float = 55.0,
) -> None:
    screen = turtle.Screen()
    screen.setup(width=950, height=950)
    screen.bgcolor("black")
    screen.title("Parametric Heart — Pure Red & Shiny White Trail")
    screen.tracer(0, 0)
    screen = turtle.Screen()
    screen.setup(width=950, height=950)
    screen.bgcolor("black")
    screen.title("Parametric Heart — Pure Red & Shiny White Trail")
    screen.tracer(0, 0)

    play_fireworks_intro(
        screen,
        waves=5,
        simultaneous_launches=4,
        sound_file="dragon-studio-fireworks-07-419025-o5mpgkof_vQtgpipB.mp3",
        birthday_song="happy_birthday.mp3",
    )

    # Main pure red line
    pen = turtle.Turtle()
    pen.hideturtle()
    pen.speed(0)
    pen.color("#FF0000")
    pen.pensize(3)

    # Shiny white tracer right behind the active drawing tip
    white_trail = turtle.Turtle()
    white_trail.hideturtle()
    white_trail.speed(0)

    t_start = -math.pi
    t_end = 59.0 * math.pi
    total_steps = int((t_end - t_start) / math.pi * steps_per_pi)

    segments: list[list[tuple[float, float]]] = []
    current_seg: list[tuple[float, float]] = []

    for i in range(total_steps + 1):
        t_val = t_start + (t_end - t_start) * (i / total_steps)
        if math.sin(t_val / 2.0) < -1e-12:
            if current_seg:
                segments.append(current_seg)
                current_seg = []
            continue
        x_val, y_val = eval_xy(t_val)
        current_seg.append((x_val * scale, y_val * scale + y_offset))

    if current_seg:
        segments.append(current_seg)

    step_counter = 0

    for seg in segments:
        if len(seg) < 2:
            continue

        pen.penup()
        pen.goto(seg[0][0], seg[0][1])
        pen.pendown()

        for idx in range(1, len(seg)):
            px, py = seg[idx]
            pen.goto(px, py)

            step_counter += 1
            if step_counter % update_every_n_steps == 0:
                white_trail.clear()
                start_idx = max(1, idx - trail_points)
                span = max(1, idx - start_idx)

                for k in range(start_idx, idx + 1):
                    ratio = (k - start_idx) / span  # 0.0 at tail -> 1.0 at shiny tip
                    x0, y0 = seg[k - 1]
                    x1, y1 = seg[k]

                    white_trail.penup()
                    white_trail.goto(x0, y0)
                    white_trail.pendown()
                    # Tapers smoothly to a bright shiny white tip
                    white_trail.pensize(1.0 + 3.5 * (ratio ** 1.5))
                    white_trail.color("#FFFFFF" if ratio > 0.35 else "#FFAAAA")
                    white_trail.goto(x1, y1)

                screen.update()
                if delay_sec > 0:
                    time.sleep(delay_sec)

    # Remove the temporary white trail once drawing finishes so pure red remains
    white_trail.clear()
    draw_shiny_text(
        text="Happy birthday my sro ",
        center_x=0.0,
        y_pos=-280.0,
        font_size=28,
        type_delay=0.065,
    )
    
    turtle.done()
    screen.update()

if __name__ == "__main__":
    draw_heart_red_with_white_trail(scale= .1)
