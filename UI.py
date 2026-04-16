import tkinter as tk
import random

root = tk.Tk()
root.title("Dice Game")
root.geometry("700x500")
root.resizable(True, True)

# -------------------- STATE --------------------

coins = 0
total_roll_sum = 0

dice_faces = [[1,2,3,4,5,6]]
active_faces = [1]

rolling = False

# -------------------- FRAMES --------------------

menu_frame = tk.Frame(root)
game_frame = tk.Frame(root)
shop_frame = tk.Frame(root)
rp_shop_frame = tk.Frame(root)
rebirth_frame = tk.Frame(root)

for f in (menu_frame, game_frame, shop_frame, rp_shop_frame, rebirth_frame):
    f.place(relwidth=1, relheight=1)

def show(frame):
    frame.tkraise()

# -------------------- MENU --------------------

tk.Label(menu_frame, text="ГОЛОВНЕ МЕНЮ", font=("Arial", 24)).pack(pady=40)

tk.Button(menu_frame, text="Почати гру",
          font=("Arial", 18),
          command=lambda: show(game_frame)).pack(pady=10)

# -------------------- GAME --------------------

canvas = tk.Canvas(game_frame, bg="white")
canvas.pack(fill="both", expand=True)

canvas.create_text(350, 80,
                   text="Клікни щоб кидати кубики",
                   font=("Arial", 16))

hud_coins = canvas.create_text(80, 20, text="Монети: 0", font=("Arial", 14))
hud_total = canvas.create_text(350, 20, text="Сума кидків: 0", font=("Arial", 14))

def update_hud():
    canvas.itemconfig(hud_coins, text=f"Монети: {coins}")
    canvas.itemconfig(hud_total, text=f"Сума кидків: {total_roll_sum}")

# -------------------- DICE --------------------

def draw_dice(number, x, y):
    canvas.create_rectangle(
        x-30, y-30, x+30, y+30,
        fill="white",
        outline="black",
        width=2,
        tags="dice"
    )

    def dot(dx, dy):
        canvas.create_oval(
            x+dx-5, y+dy-5,
            x+dx+5, y+dy+5,
            fill="black",
            tags="dice"
        )

    if number == 1:
        dot(0,0)
    elif number == 2:
        dot(-15,-15); dot(15,15)
    elif number == 3:
        dot(-15,-15); dot(0,0); dot(15,15)
    elif number == 4:
        dot(-15,-15); dot(15,-15); dot(-15,15); dot(15,15)
    elif number == 5:
        dot(-15,-15); dot(15,-15); dot(0,0); dot(-15,15); dot(15,15)
    elif number == 6:
        dot(-15,-15); dot(15,-15); dot(-15,0); dot(15,0); dot(-15,15); dot(15,15)

# -------------------- ROLL --------------------

def render_frame():
    canvas.delete("dice")
    start_x = 200

    for i in range(len(dice_faces)):
        faces = active_faces[i]
        value = random.randint(1, faces)
        draw_dice(value, start_x + i * 120, 200)

def roll_animation(step=10):
    if step <= 0:
        finish_roll()
        return

    render_frame()
    root.after(80, roll_animation, step - 1)

def finish_roll():
    global coins, total_roll_sum, rolling

    canvas.delete("dice")

    total = 0
    start_x = 200

    for i in range(len(dice_faces)):
        faces = active_faces[i]
        value = random.randint(1, faces)

        draw_dice(value, start_x + i * 120, 200)
        total += value

    coins += total
    total_roll_sum += total

    update_hud()
    update_shop()
    update_rebirth_ui()

    rolling = False

def roll():
    global rolling
    if rolling:
        return
    rolling = True
    roll_animation()

canvas.bind("<Button-1>", lambda e: roll())

# -------------------- GAME BUTTONS --------------------

tk.Button(game_frame, text="⬅ Назад",
          command=lambda: show(menu_frame)).place(relx=0.05, rely=0.9)

tk.Button(game_frame, text="💰 Магазин",
          command=lambda: show(shop_frame)).place(relx=0.25, rely=0.9)

tk.Button(game_frame, text="🔁 Rebirth",
          command=lambda: show(rebirth_frame)).place(relx=0.50, rely=0.9)

tk.Button(game_frame, text="💎 RP",
          command=lambda: show(rp_shop_frame)).place(relx=0.75, rely=0.9)

# -------------------- SHOP --------------------

shop_coins_label = tk.Label(shop_frame, text="Монети: 0", font=("Arial", 16))
shop_coins_label.pack(pady=5)

def update_shop():
    shop_coins_label.config(text=f"Монети: {coins}")

def buy(price, action=None):
    global coins
    if coins >= price:
        coins -= price
        update_hud()
        update_shop()
        if action:
            action()

def create_upgrade(title, desc, price, action=None):
    frame = tk.Frame(shop_frame)
    frame.pack(pady=8, fill="x", padx=20)

    left = tk.Frame(frame)
    left.pack(side="left")

    tk.Label(left, text=title, font=("Arial", 14)).pack(anchor="w")
    tk.Label(left, text=desc, font=("Arial", 10)).pack(anchor="w")

    tk.Label(frame, text=f"{price} 💰", font=("Arial", 14)).pack(side="right")

    tk.Button(frame, text="Купити",
              command=lambda p=price, a=action: buy(p, a)
              ).pack(side="right", padx=10)

def add_face():
    last = len(active_faces) - 1

    if active_faces[last] < 6:
        active_faces[last] += 1
    else:
        dice_faces.append([1,2,3,4,5,6])
        active_faces.append(1)

create_upgrade(
    "Кубик +1",
    "Відкриває грань або створює новий кубик",
    10,
    action=add_face
)

tk.Button(shop_frame, text="Назад",
          command=lambda: show(game_frame)).pack(pady=20)

# -------------------- RP SHOP --------------------

tk.Label(rp_shop_frame, text="RP SHOP", font=("Arial", 24)).pack(pady=10)

tk.Button(rp_shop_frame, text="Назад",
          command=lambda: show(game_frame)).pack(pady=20)

# -------------------- REBIRTH --------------------

tk.Label(rebirth_frame, text="REBIRTH MENU", font=("Arial", 24)).pack(pady=10)

rebirth_info = tk.Label(
    rebirth_frame,
    text="Збери 100 монет щоб зробити Rebirth\nСкидання кубиків + майбутні бонуси",
    font=("Arial", 12),
    justify="center"
)
rebirth_info.pack(pady=10)

rebirth_status = tk.Label(rebirth_frame, text="", font=("Arial", 14))
rebirth_status.pack(pady=5)

def update_rebirth_ui():
    if coins >= 100:
        rebirth_status.config(text="✔ Rebirth доступний", fg="green")
    else:
        rebirth_status.config(text=f"❌ Потрібно ще {100 - coins} монет", fg="red")

def do_rebirth():
    global coins, total_roll_sum, dice_faces, active_faces

    if coins < 100:
        update_rebirth_ui()
        return

    coins = 0
    total_roll_sum = 0

    dice_faces = [[1,2,3,4,5,6]]
    active_faces = [1]

    update_hud()
    update_shop()
    update_rebirth_ui()

    show(game_frame)

tk.Button(rebirth_frame,
          text="🔁 REBIRTH (100 coins)",
          font=("Arial", 14),
          command=do_rebirth).pack(pady=10)

tk.Button(rebirth_frame,
          text="⬅ Назад",
          command=lambda: show(game_frame)).pack(pady=10)

# init UI state
update_shop()
update_rebirth_ui()

# -------------------- START --------------------

show(menu_frame)
root.mainloop()