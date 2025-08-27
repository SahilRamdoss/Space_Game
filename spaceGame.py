from tkinter import *
import winsound
import threading
import time
import random
import math

WIDTH = 1000
HEIGHT = 800
menu = True
left_click_destroyed = False
SPRITE_COUNT = 4
DISPLACE = 30
MINSPEED = 25
MAXSPEED = 35
ALIVE = TRUE
LASER_SPEED = 40
PAUSE = False
LIFE = 645
LIFE_DECREMENT = 1
LASER_DURATION = 1
LASER_ON = False
ACTIVATE_LASER = True


def laser_time():
    global LASER_DURATION,LASER_ON
    time.sleep(LASER_DURATION)
    print("dd")
    LASER_ON = False


def boss_laser():
    global spacebossphoto_L1
    global spacebossphoto_Lhalf
    global spacebossphoto_L1half
    global canvas
    global spacebossphoto_L2
    global space_boss
    global spacebossphoto
    global ALIVE
    global PAUSE
    global laser_image,ship_crash
    global spaceship,LASER_ON
    while ALIVE == True:
        time.sleep(10)
        if PAUSE == False and ALIVE == True:
            canvas.delete(space_boss)
            spaceboss_lhalf = canvas.create_image(0, 0, image=spacebossphoto_Lhalf, anchor=NW)
            time.sleep(0.8)
            while PAUSE==True:
                pass
            canvas.delete(spaceboss_lhalf)
            spaceboss_l1 = canvas.create_image(0,0,image= spacebossphoto_L1, anchor = NW)
            time.sleep(0.8)
            while PAUSE==True:
                pass
            canvas.delete(spaceboss_l1)
            spaceboss_l1half = canvas.create_image(0, 0, image=spacebossphoto_L1half, anchor=NW)
            time.sleep(0.8)
            while PAUSE==True:
                pass
            canvas.delete(spaceboss_l1half)
            spaceboss_l2 = canvas.create_image(0, 0, image=spacebossphoto_L2, anchor=NW)
            time.sleep(0.8)
            while PAUSE==True:
                pass
            canvas.delete(spaceboss_l2)
            laser_object = canvas.create_image(360,180,image = laser_image,anchor = NW)
            space_boss = canvas.create_image(0, 0, image=spacebossphoto, anchor=NW)

            LASER_ON = True
            print("aa")
            ship_crash = threading.Thread(target=laser_time, args=(), daemon=True)
            ship_crash.start()
            print("ee")
            spaceship_coords = canvas.coords(spaceship)
            while LASER_ON == True:
                if 360 <= (spaceship_coords[0]) <= 600:
                    ALIVE = False
                    canvas.delete(spaceship)
                    explosion = canvas.create_image(spaceship_coords[0], spaceship_coords[1], image=explosion_image)
                    winsound.PlaySound("explosion.wav", winsound.SND_FILENAME | winsound.SND_ASYNC)
                    canvas.create_image(250, 200, image=game_over_image, anchor=NW)
                    break

            while PAUSE==True:
                pass
            if ALIVE == TRUE:
                canvas.delete(laser_object)
            print("ssdd")
            time.sleep(2)
            if ALIVE == FALSE:
                break






def boss_lifepoints():
    global LIFE
    global LIFE_DECREMENT
    global boss_life
    global ALIVE
    global canvas,win_image
    LIFE -= LIFE_DECREMENT
    canvas.delete(boss_life)
    boss_life = canvas.create_rectangle(305, 5, LIFE, 20, fill="red")
    time.sleep(0.5)
    canvas.delete(boss_life)
    boss_life = canvas.create_rectangle(305, 5, LIFE, 20, fill="green")
    if LIFE <= 305:
        canvas.delete(boss_life)
        boss_life = canvas.create_rectangle(305, 5, 645, 20, fill="white")
        canvas.create_image(375,259,image = win_image,anchor = NW)
        winsound.PlaySound("win_sound.wav", winsound.SND_FILENAME|winsound.SND_ASYNC)
        ALIVE = False


def move_laser(laser):
    boss_hit = False
    while (canvas.coords(laser))[1] > 0 and boss_hit == False:
        if PAUSE == False :
            canvas.move(laser, 0, -LASER_SPEED)
            time.sleep(0.1)
            if (300<=canvas.coords(laser)[0]<=650) and canvas.coords(laser)[1]<=200:
                boss_hit = True
    canvas.delete(laser)
    if boss_hit == True:
        boss_lifepoints()


def ship_laser(event):
    if PAUSE == False and ALIVE == True:
        ship = canvas.coords(spaceship)
        laser = canvas.create_rectangle(ship[0] - 5, ship[1] - 30, ship[0] + 5, ship[1] - 47, fill="white")
        laser_thread = threading.Thread(target=move_laser, args=(laser,))  # argument passed is a tuple
        laser_thread.start()


def move_sprites():
    global PAUSE
    time.sleep(4)
    spaceship_coords = canvas.coords(spaceship)
    while ALIVE == True:
        if PAUSE == False:
            for index in range(SPRITE_COUNT):
                canvas.move(enemies[index], 0, enemydetails[index].speed)
                ship = canvas.coords(enemies[index])
                if ship[1] >= HEIGHT:
                    new_position = random.randint(0, WIDTH)
                    canvas.move(enemies[index], -ship[0] + new_position, -ship[1])
                time.sleep(0.01)


class Enemy_ships():
    def __init__(self,position,speed,sleep_dur):
        self.speed = speed
        self.sleep = sleep_dur

    def check_collision(self, missile):
        global ALIVE
        while ALIVE == True:
            missile_coords = canvas.coords(missile)
            spaceship_coords = canvas.coords(spaceship)
            xdisplacement = abs(missile_coords[0] - spaceship_coords[0])
            ydisplacement = abs(missile_coords[1] - spaceship_coords[1])
            distance = math.sqrt(pow(xdisplacement, 2) + pow(ydisplacement, 2))
            if distance <= 50:
                ALIVE = False
                canvas.delete(missile)
                canvas.delete(spaceship)
                explosion = canvas.create_image(spaceship_coords[0],spaceship_coords[1],image= explosion_image)
                winsound.PlaySound("explosion.wav", winsound.SND_FILENAME|winsound.SND_ASYNC)
                canvas.create_image(250, 200, image=game_over_image, anchor=NW)




def pause_game():
    global PAUSE
    if ALIVE:
        PAUSE = not PAUSE


def left_click(event):
    if ALIVE:
        global left_click_destroyed
        if left_click_destroyed == False:
            canvas.delete(tap_text)
            left_click_destroyed = not left_click_destroyed


def move_up(event):
    if ALIVE:
        if PAUSE== False:
            canvas.move(spaceship, 0, -DISPLACE)
            shipcoords = canvas.coords(spaceship)
            if shipcoords[1] == spaceshipphoto.height():
                canvas.move(spaceship, 0, DISPLACE)
            new_window.update()



def move_down(event):
    if ALIVE:
        if PAUSE == False:
            canvas.move(spaceship, 0, DISPLACE)
            shipcoords = canvas.coords(spaceship)
            if shipcoords[1] == HEIGHT:
                canvas.move(spaceship, 0, -DISPLACE)
            new_window.update()


def move_left(event):
    if ALIVE:
        if PAUSE == False:
            canvas.move(spaceship, -DISPLACE, 0)
            shipcoords = canvas.coords(spaceship)
            if shipcoords[0] == 0:
                canvas.move(spaceship, DISPLACE, 0)
            new_window.update()


def move_right(event):
    if ALIVE:
        if PAUSE == False:
            canvas.move(spaceship, DISPLACE, 0)
            shipcoords = canvas.coords(spaceship)
            if shipcoords[0] == WIDTH:
                canvas.move(spaceship, -DISPLACE, 0)
            new_window.update()


def play():
    global menu
    menu = False
    window.destroy()


def menu_music():
    global menu
    winsound.PlaySound("spacesound.wav",winsound.SND_FILENAME | winsound.SND_ASYNC)
    # Play music asynchronously that is once it starts playing, thread continues with other instructions after it
    while menu == True:
        if menu == False:
            winsound.PlaySound(None, winsound.SND_PURGE)
            # Stops all music being played
    winsound.PlaySound("countdown.wav",winsound.SND_FILENAME | winsound.SND_ASYNC )
    time.sleep(4)
    winsound.PlaySound("spacesound2.wav",winsound.SND_LOOP | winsound.SND_ASYNC)

###############################################################################################################

window = Tk()

screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

x = int((screen_width / 2) - (WIDTH / 2))
y = int((screen_height / 2) - (HEIGHT / 2)) - 40
icon = PhotoImage(file="Spaceship.png")
window.title("Spaceship Game")
window.geometry(f"{WIDTH}x{HEIGHT}+{x}+{y}")
window.resizable(False,False)
window.iconphoto(True, icon)

spacephoto = PhotoImage(file="Space.png")
canvas = Canvas(window, bg="black", height=HEIGHT, width=WIDTH)
canvas.pack()
canvas.create_image(0, 0, image=spacephoto, anchor=NW)

introlabel = canvas.create_text(500, 100, text="SPACE BATTLE 2.0", font=("ENGRAVERS MT", 40, "bold"),
                                    disabledfill="#1f4277",
                                    state=DISABLED)

spaceship2photo = PhotoImage(file="Spaceship2.png")
canvas.create_image(500, 350, image=spaceship2photo)

frame = Frame(window, bg="black")
frame.place(x=325, y=600)
playbutton = Button(frame,
                        text="START MATCH",
                        font=("ENGRAVERS MT", 20, "bold"),
                        bg="black",
                        fg="#1f4277",
                        command=play,
                        relief=FLAT,
                        activeforeground="#1f4277",
                        activebackground="black")
playbutton.pack()

exitbutton = Button(frame,
                        text="EXIT",
                        font=("ENGRAVERS MT", 20, "bold"),
                        bg="black",
                        fg="#1f4277",
                        command=quit,
                        relief=FLAT,
                        activeforeground="#1f4277",
                        activebackground="black"
                        )
exitbutton.pack()
music = threading.Thread(target=menu_music, args=(), daemon=True)
music.start()

window.mainloop()

####################################################################################################################


new_window = Tk()

screen_width = new_window.winfo_screenwidth()
screen_height = new_window.winfo_screenheight()

x = int((screen_width / 2) - (WIDTH / 2))
y = int((screen_height / 2) - (HEIGHT / 2)) - 40

icon = PhotoImage(file="Spaceship.png")
new_window.title("Spaceship Game")
new_window.geometry(f"{WIDTH}x{HEIGHT}+{x}+{y}")
new_window.resizable(False, False)
new_window.iconphoto(True, icon)
new_space = PhotoImage(file="space2.png")

canvas = Canvas(new_window, width=WIDTH, height=HEIGHT)
canvas.pack()
canvas.create_image(0, 0, image=new_space, anchor=NW)

spaceshipphoto = PhotoImage(file="Spaceship.png")
spaceship = canvas.create_image(500, 700, image=spaceshipphoto)

new_window.bind("<Up>", move_up)
new_window.bind("<Down>", move_down)
new_window.bind("<Left>", move_left)
new_window.bind("<Right>", move_right)
new_window.bind("<Button-1>",left_click)
new_window.bind("<space>", ship_laser)

tap_text = canvas.create_text(500, 300, text="<LEFT CLICK ON SCREEN TO PLAY>",
                   font=("ENGRAVERS MT", 30, "bold"),
                   disabledfill="#1f4277",
                   state=DISABLED
                   )

enemies = []
enemydetails = []
enemy_ship = PhotoImage(file="missile.png")
explosion_image = PhotoImage(file = "explosion.png")
game_over_image = PhotoImage(file = "game_over1.png")
laser_image = PhotoImage(file = "laser_beam.png")
for index in range(SPRITE_COUNT):
    enemy_position = random.randint(0, WIDTH)
    sleeping = random.randint(1, 3)
    speed = random.randint(MINSPEED, MAXSPEED)
    enemies.append(canvas.create_image(enemy_position, -20, image=enemy_ship))
    enemydetails.append(Enemy_ships(enemy_position, speed, sleeping))


spacebossphoto = PhotoImage(file = "Spaceship boss.png")
spacebossphoto_Lhalf = PhotoImage(file = "Spaceship boss L0.5.png")
spacebossphoto_L1 = PhotoImage(file = "Spaceship boss L1.png")
spacebossphoto_L1half = PhotoImage(file = "Spaceship boss L1.5.png")
spacebossphoto_L2 = PhotoImage(file = "Spaceship boss L2.png")
win_image = PhotoImage(file="you_win.png")
space_boss = canvas.create_image(0,0,image= spacebossphoto, anchor = NW)

sprites_thread = threading.Thread(target = move_sprites, args = (),daemon = True)
sprites_thread.start()

pause_button = Button(new_window,
                      text = "Pause",
                      font = ("ENGRAVERS MT", 10, "bold" ),
                      bg = "grey",
                      fg = "black",
                      activebackground = "grey",
                      activeforeground = "black",
                      command = pause_game)

exit_button = Button(new_window,
                      text = "Exit",
                      font = ("ENGRAVERS MT", 10, "bold" ),
                      bg = "grey",
                      fg = "black",
                      activebackground = "grey",
                      activeforeground = "black",
                      command = quit)

pause_button.place(x=WIDTH-100,y=10)
exit_button.place(x=10,y=10)

threads = []
for index in range(SPRITE_COUNT):
    threads.append(threading.Thread(target=enemydetails[index].check_collision, args = (enemies[index],)))
    threads[index].start()

boss_lifesize = canvas.create_rectangle(300,0,650,25,fill = "white")
boss_life = canvas.create_rectangle(305, 5, LIFE, 20, fill="green")

if ACTIVATE_LASER == True:
    laser_thread = threading.Thread(target=boss_laser, args=(), daemon=True)
    laser_thread.start()


new_window.mainloop()