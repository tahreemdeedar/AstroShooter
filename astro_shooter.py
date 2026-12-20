import tkinter as tk
import random

WIDTH = 500
HEIGHT = 600

# Game data
score = 0
high_score = 0         # best score since the game was opened
lives = 3
running = False
loop_id = None           # the next scheduled game loop
shields = 2
shield_time = 0          # loops of immunity left
enemy_count = 0
bullets = []
keys_held = set()        # keys being pressed right now
cooldown = 0             # wait time before the next shot
enemies = []


def start_game():
    """Reset everything and start a new game."""
    global score, lives, running, shields, shield_time
    if loop_id:
        window.after_cancel(loop_id)     # stop the old loop
    score = 0
    lives = 3
    shields = 2
    shield_time = 0
    running = True
    bullets.clear()
    enemies.clear()
    canvas.delete("game")            # remove old shapes
    canvas.delete("player")
    draw_player()
    update_label()
    game_loop()


def draw_player():
    canvas.create_polygon(250, 560, 240, 585, 250, 575, 260, 585,
                          fill="orange", tags="player")          # flame
    canvas.create_polygon(250, 510, 262, 540, 285, 565, 260, 560,
                          250, 568, 240, 560, 215, 565, 238, 540,
                          fill="cyan", outline="white", tags="player")
    canvas.create_oval(244, 530, 256, 552, fill="blue", tags="player")


def use_shield(event):
    """Make the ship immune for a few seconds."""
    global shields, shield_time
    if running and shields > 0 and shield_time == 0:
        shields = shields - 1
        shield_time = 150                # 150 loops is about 5 seconds
        x1, y1, x2, y2 = canvas.bbox("player")
        canvas.create_oval(x1 - 10, y1 - 10, x2 + 10, y2 + 10, width=3,
                           outline="lime", tags=("player", "shield", "game"))
        update_label()


def update_label():
    level = score // 100 + 1             # new level every 100 points
    info.config(text="Level: " + str(level) + "   Score: " + str(score) +
                "   Best: " + str(high_score) + "   Lives: " + str(lives) +
                "   Shields: " + str(shields))


def move_ship(dx):
    """Move the ship, but never past the edges."""
    x1, y1, x2, y2 = canvas.bbox("player")
    dx = max(dx, -x1)                    # left edge
    dx = min(dx, WIDTH - x2)             # right edge
    canvas.move("player", dx, 0)


def key_down(event):
    keys_held.add(event.keysym)


def key_up(event):
    keys_held.discard(event.keysym)


def handle_keys():
    """Check all held keys, so we can move and shoot together."""
    global cooldown
    if cooldown > 0:
        cooldown = cooldown - 1
    if "Left" in keys_held:
        move_ship(-10)
    if "Right" in keys_held:
        move_ship(10)
    if "space" in keys_held and cooldown == 0:
        shoot(None)
        cooldown = 6                     # about 5 shots per second


def shoot(event):
    if running:
        x1, y1, x2, y2 = canvas.bbox("player")
        x = (x1 + x2) // 2               # middle of the ship
        bullet = canvas.create_rectangle(x - 3, 505, x + 3, 520,
                                         fill="yellow", tags="game")
        bullets.append(bullet)


def mouse_move(event):
    """The ship follows the mouse left and right."""
    if running:
        x1, y1, x2, y2 = canvas.bbox("player")
        middle = (x1 + x2) // 2
        move_ship(event.x - middle)


def create_enemy():
    """Draw an alien saucer. All its parts share one tag."""
    global enemy_count
    enemy_count = enemy_count + 1
    name = "enemy" + str(enemy_count)
    x = random.randint(20, WIDTH - 50)
    parts = (name, "game")
    canvas.create_oval(x + 8, 0, x + 22, 13, fill="lightblue", tags=parts)
    canvas.create_oval(x, 7, x + 30, 19, fill="red", outline="white", tags=parts)
    for light in [6, 14, 22]:
        canvas.create_oval(x + light, 12, x + light + 3, 15,
                           fill="yellow", tags=parts)
    enemies.append(name)


def touching(a, b):
    """Check if the boxes around two shapes overlap."""
    ax1, ay1, ax2, ay2 = canvas.bbox(a)
    bx1, by1, bx2, by2 = canvas.bbox(b)
    return ax1 < bx2 and ax2 > bx1 and ay1 < by2 and ay2 > by1


def move_bullets():
    for bullet in bullets[:]:            # [:] loops over a copy
        canvas.move(bullet, 0, -15)
        if canvas.coords(bullet)[3] < 0:     # left the screen
            canvas.delete(bullet)
            bullets.remove(bullet)


def move_enemies():
    global score, lives
    level = score // 100 + 1
    speed = min(3 + level, 10)           # higher level = faster, up to 10

    for enemy in enemies[:]:
        if lives <= 0:                   # game is already over
            break
        canvas.move(enemy, 0, speed)

        # Did a bullet hit this enemy?
        hit = False
        for bullet in bullets[:]:
            if touching(bullet, enemy):
                canvas.delete(bullet)
                bullets.remove(bullet)
                score = score + 10
                hit = True
                break

        # Did the enemy hit the ship?
        if not hit and touching(enemy, "player"):
            if shield_time == 0:         # no damage while immune
                lives = lives - 1
            hit = True

        # Enemies that leave the screen just disappear
        if canvas.bbox(enemy)[1] > HEIGHT:
            hit = True

        if hit:
            canvas.delete(enemy)
            enemies.remove(enemy)
            update_label()


def game_loop():
    global running, shield_time, loop_id, high_score
    if shield_time > 0:
        shield_time = shield_time - 1
        if shield_time == 0:
            canvas.delete("shield")

    if random.randint(1, 50) == 1:       # sometimes add an enemy
        create_enemy()

    handle_keys()
    move_bullets()
    move_enemies()

    if lives <= 0:
        running = False
        if score > high_score:
            high_score = score
        update_label()
        canvas.create_text(250, 300, text="GAME OVER", fill="white",
                           font=("Arial", 32, "bold"), tags="game")
    else:
        loop_id = window.after(30, game_loop)      # run again after 30 ms


# ---------- Interface ----------
window = tk.Tk()
window.title("Astro Shooter")

info = tk.Label(window, text="Press START to play", font=("Arial", 16))
info.pack()

canvas = tk.Canvas(window, width=WIDTH, height=HEIGHT, bg="black")
canvas.pack()

for i in range(60):                      # background stars
    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT)
    canvas.create_oval(x, y, x + 2, y + 2, fill="white")

draw_player()

tk.Button(window, text="START / RESTART", font=("Arial", 14),
          command=start_game, takefocus=0).pack(pady=5)

tk.Label(window, text="Move: mouse or arrows   Shoot: click or Space   Shield: S").pack()

window.bind("<KeyPress>", key_down)
window.bind("<KeyRelease>", key_up)
window.bind("s", use_shield)
canvas.bind("<Motion>", mouse_move)      # move with the mouse
canvas.bind("<Button-1>", shoot)         # left click to shoot
window.focus_force()                     # make the keys work
window.bind("S", use_shield)

window.mainloop()
