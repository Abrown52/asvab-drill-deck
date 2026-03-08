"""Galaxy Attack - simple arcade shooter in tkinter.

Controls:
- Left/Right arrows or A/D: move ship
- Space: fire
- P: pause/resume
- R: restart after game over
"""

from __future__ import annotations

import random
import tkinter as tk

WIDTH = 900
HEIGHT = 620
FPS_MS = 16

PLAYER_SPEED = 460
PLAYER_COOLDOWN = 0.18
PLAYER_BULLET_SPEED = 560
ENEMY_BULLET_SPEED = 260
ENEMY_FIRE_RATE = 0.10
ENEMY_DROP = 24
ENEMY_STEP_BASE = 40


class GalaxyAttack:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Galaxy Attack")
        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="#030711", highlightthickness=0)
        self.canvas.pack(fill=tk.BOTH, expand=True)

        self.keys: set[str] = set()
        self.root.bind("<KeyPress>", self.on_key_down)
        self.root.bind("<KeyRelease>", self.on_key_up)

        self.last_ms: int | None = None
        self.stars = [(random.randint(0, WIDTH), random.randint(0, HEIGHT), random.choice((1, 1, 2))) for _ in range(180)]

        self.reset()
        self.loop()

    def reset(self) -> None:
        self.player_x = WIDTH / 2
        self.player_y = HEIGHT - 58
        self.player_lives = 3
        self.score = 0
        self.level = 1
        self.paused = False
        self.game_over = False
        self.cooldown = 0.0
        self.flash = 0.0
        self.message = ""

        self.player_bullets: list[dict[str, float]] = []
        self.enemy_bullets: list[dict[str, float]] = []
        self.enemies: list[dict[str, float | bool]] = []

        self.enemy_dir = 1
        self.enemy_speed = ENEMY_STEP_BASE
        self.enemy_move_clock = 0.0

        self.spawn_wave()

    def spawn_wave(self) -> None:
        self.enemies.clear()
        rows = min(6, 3 + self.level)
        cols = 10
        start_x = 120
        start_y = 90
        gap_x = 64
        gap_y = 52

        palette = ["#7ee6ff", "#9eff7a", "#ffd56e", "#ff8d7a", "#cf94ff", "#b4ffea"]
        for r in range(rows):
            for c in range(cols):
                self.enemies.append(
                    {
                        "x": start_x + c * gap_x,
                        "y": start_y + r * gap_y,
                        "alive": True,
                        "type": r % 3,
                        "color": palette[r % len(palette)],
                    }
                )

        self.enemy_dir = 1
        self.enemy_speed = ENEMY_STEP_BASE + self.level * 5
        self.enemy_move_clock = 0.0

    def on_key_down(self, event: tk.Event) -> None:
        k = event.keysym
        self.keys.add(k)

        if k.lower() == "p" and not self.game_over:
            self.paused = not self.paused

        if k.lower() == "r" and self.game_over:
            self.reset()

        if k == "space":
            self.try_fire()

    def on_key_up(self, event: tk.Event) -> None:
        self.keys.discard(event.keysym)

    def try_fire(self) -> None:
        if self.game_over or self.paused or self.cooldown > 0:
            return
        self.cooldown = PLAYER_COOLDOWN
        self.player_bullets.append({"x": self.player_x, "y": self.player_y - 18, "vy": -PLAYER_BULLET_SPEED})

    def update_player(self, dt: float) -> None:
        move = 0.0
        low = {k.lower() for k in self.keys}
        if "left" in self.keys or "a" in low:
            move -= PLAYER_SPEED * dt
        if "right" in self.keys or "d" in low:
            move += PLAYER_SPEED * dt

        self.player_x = max(26, min(WIDTH - 26, self.player_x + move))

    def update_enemies(self, dt: float) -> None:
        alive = [e for e in self.enemies if bool(e["alive"])]
        if alive:
            self.enemy_random_fire(dt, alive)

        self.enemy_move_clock += dt
        step_interval = max(0.08, 0.42 - self.level * 0.02)
        if self.enemy_move_clock < step_interval:
            return
        self.enemy_move_clock = 0.0

        alive = [e for e in self.enemies if bool(e["alive"])]
        if not alive:
            self.level += 1
            self.score += 250
            self.spawn_wave()
            self.message = f"Wave {self.level}"
            return

        edge_hit = False
        for e in alive:
            nx = float(e["x"]) + self.enemy_dir * self.enemy_speed * dt
            if nx < 40 or nx > WIDTH - 40:
                edge_hit = True
                break

        if edge_hit:
            self.enemy_dir *= -1
            for e in alive:
                e["y"] = float(e["y"]) + ENEMY_DROP
                if float(e["y"]) > self.player_y - 26:
                    self.player_lives = 0
                    self.game_over = True
                    self.message = "GAME OVER - Press R"
        else:
            for e in alive:
                e["x"] = float(e["x"]) + self.enemy_dir * self.enemy_speed * dt

    def enemy_random_fire(self, dt: float, alive: list[dict[str, float | bool]]) -> None:
        if len(self.enemy_bullets) > 18:
            return
        shot_p = min(0.55, (ENEMY_FIRE_RATE + self.level * 0.025) * dt)
        shooters = [e for e in alive if random.random() < shot_p]
        for s in shooters[:2]:
            self.enemy_bullets.append(
                {
                    "x": float(s["x"]),
                    "y": float(s["y"]) + 14,
                    "vy": ENEMY_BULLET_SPEED + self.level * 22 + random.uniform(-12, 26),
                }
            )

    def update_bullets(self, dt: float) -> None:
        for b in self.player_bullets:
            b["y"] = float(b["y"]) + float(b["vy"]) * dt
        for b in self.enemy_bullets:
            b["y"] = float(b["y"]) + float(b["vy"]) * dt

        self.player_bullets = [b for b in self.player_bullets if float(b["y"]) > -20]
        self.enemy_bullets = [b for b in self.enemy_bullets if float(b["y"]) < HEIGHT + 20]

    def check_hits(self) -> None:
        for bullet in self.player_bullets:
            if bullet.get("dead"):
                continue
            bx = float(bullet["x"])
            by = float(bullet["y"])
            for enemy in self.enemies:
                if not bool(enemy["alive"]):
                    continue
                ex = float(enemy["x"])
                ey = float(enemy["y"])
                if abs(bx - ex) < 22 and abs(by - ey) < 18:
                    enemy["alive"] = False
                    bullet["dead"] = 1
                    self.score += 25 + self.level * 2
                    break

        self.player_bullets = [b for b in self.player_bullets if not b.get("dead")]

        if self.flash > 0:
            return

        for bullet in self.enemy_bullets:
            bx = float(bullet["x"])
            by = float(bullet["y"])
            if abs(bx - self.player_x) < 20 and abs(by - self.player_y) < 14:
                bullet["dead"] = 1
                self.player_lives -= 1
                self.flash = 0.15
                if self.player_lives <= 0:
                    self.game_over = True
                    self.message = "GAME OVER - Press R"
                break

        self.enemy_bullets = [b for b in self.enemy_bullets if not b.get("dead")]

    def update(self, dt: float) -> None:
        self.cooldown = max(0.0, self.cooldown - dt)
        self.flash = max(0.0, self.flash - dt)

        if self.game_over or self.paused:
            return

        self.update_player(dt)
        self.update_enemies(dt)
        self.update_bullets(dt)
        self.check_hits()

    def draw_starfield(self) -> None:
        for i, (sx, sy, sz) in enumerate(self.stars):
            ny = sy + (0.6 + sz * 0.8)
            if ny > HEIGHT:
                ny = 0
                sx = random.randint(0, WIDTH)
            self.stars[i] = (sx, ny, sz)
            c = "#9bb4ff" if sz == 1 else "#d5e3ff"
            self.canvas.create_oval(sx, ny, sx + sz, ny + sz, fill=c, outline="")

    def draw_player(self) -> None:
        x = self.player_x
        y = self.player_y
        self.canvas.create_polygon(
            x,
            y - 20,
            x + 18,
            y + 16,
            x + 8,
            y + 11,
            x - 8,
            y + 11,
            x - 18,
            y + 16,
            fill="#6be6ff",
            outline="#b0f7ff",
            width=2,
        )
        self.canvas.create_rectangle(x - 4, y - 8, x + 4, y + 8, fill="#ffda87", outline="")

    def draw_enemy(self, e: dict[str, float | bool]) -> None:
        x = float(e["x"])
        y = float(e["y"])
        c = str(e["color"])
        t = int(e["type"])
        hull = "#95a3b8"
        hull_dark = "#59667a"
        canopy = "#7edbff"
        engine = "#ffae61"

        if t == 0:
            # Disc interceptor
            self.canvas.create_oval(x - 23, y - 10, x + 23, y + 10, fill=hull, outline="#d8e0ea", width=1)
            self.canvas.create_oval(x - 13, y - 13, x + 13, y + 2, fill=canopy, outline="")
            self.canvas.create_polygon(x - 22, y - 2, x - 10, y - 1, x - 8, y + 5, x - 20, y + 5, fill=hull_dark, outline="")
            self.canvas.create_polygon(x + 22, y - 2, x + 10, y - 1, x + 8, y + 5, x + 20, y + 5, fill=hull_dark, outline="")
            self.canvas.create_rectangle(x - 12, y + 8, x + 12, y + 11, fill=c, outline="")
            self.canvas.create_rectangle(x - 15, y + 9, x - 9, y + 14, fill=engine, outline="")
            self.canvas.create_rectangle(x + 9, y + 9, x + 15, y + 14, fill=engine, outline="")
        elif t == 1:
            # Delta-wing fighter
            self.canvas.create_polygon(
                x,
                y - 20,
                x + 24,
                y + 13,
                x + 10,
                y + 8,
                x,
                y + 14,
                x - 10,
                y + 8,
                x - 24,
                y + 13,
                fill=hull,
                outline="#d8e0ea",
                width=1,
            )
            self.canvas.create_polygon(x - 4, y - 9, x + 4, y - 9, x + 2, y + 2, x - 2, y + 2, fill=canopy, outline="")
            self.canvas.create_line(x - 14, y + 10, x + 14, y + 10, fill=c, width=2)
            self.canvas.create_rectangle(x - 7, y + 12, x - 1, y + 16, fill=engine, outline="")
            self.canvas.create_rectangle(x + 1, y + 12, x + 7, y + 16, fill=engine, outline="")
        else:
            # Heavy gunship
            self.canvas.create_polygon(
                x - 11,
                y - 16,
                x + 11,
                y - 16,
                x + 13,
                y + 11,
                x - 13,
                y + 11,
                fill=hull,
                outline="#d8e0ea",
                width=1,
            )
            self.canvas.create_polygon(x - 22, y - 2, x - 13, y - 8, x - 13, y + 8, x - 22, y + 5, fill=hull_dark, outline="#d8e0ea")
            self.canvas.create_polygon(x + 22, y - 2, x + 13, y - 8, x + 13, y + 8, x + 22, y + 5, fill=hull_dark, outline="#d8e0ea")
            self.canvas.create_rectangle(x - 6, y - 11, x + 6, y - 2, fill=canopy, outline="")
            self.canvas.create_rectangle(x - 9, y + 3, x + 9, y + 6, fill=c, outline="")
            self.canvas.create_rectangle(x - 9, y + 11, x - 2, y + 16, fill=engine, outline="")
            self.canvas.create_rectangle(x + 2, y + 11, x + 9, y + 16, fill=engine, outline="")

    def draw_hud(self) -> None:
        self.canvas.create_text(18, 18, anchor="nw", text=f"Score: {self.score}", fill="#d8e8ff", font=("Menlo", 15, "bold"))
        self.canvas.create_text(18, 42, anchor="nw", text=f"Level: {self.level}", fill="#96c6ff", font=("Menlo", 12, "bold"))
        self.canvas.create_text(WIDTH - 18, 18, anchor="ne", text=f"Lives: {self.player_lives}", fill="#ffd1d1", font=("Menlo", 15, "bold"))
        self.canvas.create_text(WIDTH // 2, 18, anchor="n", text="Arrow Keys / A-D move   SPACE fire   P pause", fill="#9cb0cf", font=("Menlo", 11))

        if self.paused:
            self.canvas.create_text(WIDTH // 2, HEIGHT // 2 - 15, text="PAUSED", fill="#fff4be", font=("Menlo", 34, "bold"))
        if self.message and not self.game_over:
            self.canvas.create_text(WIDTH // 2, 60, text=self.message, fill="#fff4be", font=("Menlo", 18, "bold"))
        if self.game_over:
            self.canvas.create_text(WIDTH // 2, HEIGHT // 2 - 20, text="GAME OVER", fill="#ff9e9e", font=("Menlo", 42, "bold"))
            self.canvas.create_text(WIDTH // 2, HEIGHT // 2 + 22, text="Press R to restart", fill="#ffe6b5", font=("Menlo", 18, "bold"))

    def draw(self) -> None:
        self.canvas.delete("all")
        self.canvas.create_rectangle(0, 0, WIDTH, HEIGHT, fill="#030711", outline="")
        self.draw_starfield()

        for b in self.player_bullets:
            x = float(b["x"])
            y = float(b["y"])
            self.canvas.create_rectangle(x - 2, y - 8, x + 2, y + 8, fill="#8df8ff", outline="")

        for b in self.enemy_bullets:
            x = float(b["x"])
            y = float(b["y"])
            self.canvas.create_oval(x - 3, y - 3, x + 3, y + 3, fill="#ff986f", outline="")

        for enemy in self.enemies:
            if bool(enemy["alive"]):
                self.draw_enemy(enemy)

        if not self.game_over:
            self.draw_player()

        if self.flash > 0:
            self.canvas.create_rectangle(0, 0, WIDTH, HEIGHT, fill="#ffb7b7", outline="", stipple="gray25")

        self.draw_hud()

    def loop(self) -> None:
        now = int(self.root.tk.call("clock", "milliseconds"))
        if self.last_ms is None:
            self.last_ms = now
        dt = max(0.001, min(0.04, (now - self.last_ms) / 1000.0))
        self.last_ms = now

        self.update(dt)
        self.draw()
        self.root.after(FPS_MS, self.loop)


def main() -> None:
    root = tk.Tk()
    root.resizable(False, False)
    GalaxyAttack(root)
    root.mainloop()


if __name__ == "__main__":
    main()
