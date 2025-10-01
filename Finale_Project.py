import tkinter as tft
import threading
import playsound
import random
import time
from PIL import Image, ImageTk
# Функция для воспроизведения музыки
audioline = ["C:/Users/andri/Downloads/theawakened.mp3",'C:/Users/andri/Downloads/fasterthanlight.wav']
def bg_music():
    for i in audioline:
        playsound.playsound(i)
        time.sleep(5)
audio_thread = threading.Thread(target=bg_music)
audio_thread.daemon = True
audio_thread.start()

# Создаем главное окно
root = tft.Tk()

def sfx_engine_stop():
    playsound.playsound("C:/Users/andri/Desktop/8bit-lose-life-sound-wav-97245.mp3")
def sfx_health_plus():
    playsound.playsound("C:/Users/andri/Desktop/ship_designer_add_utility_02.wav")
def sfx_alert():
    playsound.playsound("C:/Users/andri/Desktop/event_red_alert.wav")
def sfx_fuel_pick():
    playsound.playsound("C:/Users/andri/Desktop/queuing_building_01.mp3")
def sfx_hit():
    playsound.playsound("C:/Users/andri/Desktop/fleet_under_attack.wav")
def sfx_game_win():
    playsound.playsound("C:/Users/andri/Desktop/evn_fc_observation_01.wav")
def sfx_booster_pick():
    playsound.playsound("C:/Users/andri/Desktop/active_buildings_01.wav")
def sfx_ammo_pick():
    playsound.playsound("C:/Users/andri/Desktop/ship_designer_add_weapon_03.wav")
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
# Устанавливаем окно в полноэкранный режим
root.attributes("-fullscreen", True)
posx = screen_width / 2 - 30
posy = screen_height / 2 +100
# Устанавливаем заголовок окна
root.title('Space Adventures')

score = 0
speed = 3000.0
fuel = 10.0
health = 10.0
ammo_amount = 100


cord_x_fuel = random.randint(0,screen_width/4)
cord_y_fuel = 0
cord_x_health = random.randint(0,screen_width/4)
cord_y_health = 0
cord_x_enemy = random.randint(0,screen_width/4)
cord_y_enemy = 0
cord_x_booster = random.randint(0,screen_width/4)
cord_y_booster = 0
cord_x_ammo = random.randint(0,screen_width/4)
cord_y_ammo = 0

bullet_posx = 0
bullet_posy = 0

chance = random.randint(0,1000)
game_start = 0

game_over_flag = 0
bullet_flag= 0
start_flag = 0
start_prog  = 0
settings_flag = 0
mode = 0
fuel_consumption = 100000
health_consumtion = 15
def rgb_to_hex(r, g, b):
    return f'#{r:02x}{g:02x}{b:02x}'

# Создаем холст для рисования
draw = tft.Canvas(root, width=screen_width, height=screen_height, background='black')
draw.pack()
def draw_text(x,y,text,color):
    draw.create_text(x, y, text=text, fill=color, font=('andromeda', 20,'bold'),justify='left')

# Функция для рисования космического корабля

def delete_sqare(x1,y1,x2,y2,color):
    draw.create_rectangle(x1,y1,x2,y2,fill = color)

def draw_main_menu():
    global start_flag
    draw.delete("all")
    draw_text(screen_width/2,screen_height/2,'Space Adventures','white')
    draw_text(screen_width/2,screen_height/2+50,'Press "Space" to start','white')
    draw_text(screen_width / 2, screen_height / 2 + 100, 'Control keys: "A" "S" "D" ', 'red')
    draw_text(screen_width / 2, screen_height / 2 + 150, 'Press "ESC" to close the game', 'red')
    draw_text(screen_width / 2, screen_height / 2 + 200, 'Your task is to get speed >3000 km/h', 'cyan')
    draw_text(screen_width / 2, screen_height / 2 + 250, 'Press "P" to open settings', 'red')

    start_flag = 0
def start(event):
    global start_flag
    global settings_flag
    if(start_flag == 0):
        draw.delete("all")
        start_flag = 1
    elif(start_flag >=2):
        draw.delete("all")
        start_flag = 0
        settings_flag = 0
def draw_spaceship(posx, posy):
    global speed
    global fuel
    triangle_x1 = 40 + posx
    triangle_x2 = 80 + posx
    triangle_x3 =  0+ posx

    triangle_y1 = 110 + posy
    triangle_y2 = 200 + posy
    triangle_y3 = 200 + posy

    draw.create_polygon(triangle_x1, triangle_y1, triangle_x2, triangle_y2, triangle_x3, triangle_y3, fill='#01A4F4', outline='black')
    draw.create_line(triangle_x1, triangle_y1 - 30, triangle_x1, triangle_y1 + 3, fill='yellow', width='3')
    draw.create_line(triangle_x2, triangle_y2 - 30, triangle_x2, triangle_y2, fill='yellow', width='3')
    draw.create_line(triangle_x3, triangle_y3 - 30, triangle_x3, triangle_y3, fill='yellow', width='3')
def draw_enemy(posx,posy):
    # delete_sqare(posx-200,posy+50,posx+400,posy+200,'black')
    triangle_x1 = 40 + posx
    triangle_x2 = 80 + posx
    triangle_x3 =  0+ posx

    triangle_y1 = 110 + posy
    triangle_y2 = posy
    triangle_y3 = posy

    draw.create_polygon(triangle_x1, triangle_y1, triangle_x2, triangle_y2, triangle_x3, triangle_y3, fill='red', outline='red')
    draw.create_line(triangle_x1, triangle_y1 + 30, triangle_x1, triangle_y1 + 3, fill='yellow', width='3')
    draw.create_line(triangle_x2, triangle_y2 + 30, triangle_x2, triangle_y2, fill='yellow', width='3')
    draw.create_line(triangle_x3, triangle_y3 + 30, triangle_x3, triangle_y3, fill='yellow', width='3')


def draw_firstaid(posx,posy):
    rectangle_x1 = posx
    rectangle_x2 = posx+150
    rectangle_y1 = posy
    rectangle_y2 = posy-80
    draw.create_rectangle(rectangle_x1,rectangle_y1,rectangle_x2,rectangle_y2,fill = 'red')
    draw.create_rectangle(rectangle_x1+30, rectangle_y1-30, rectangle_x2-30, rectangle_y2+30, fill='white')
    draw.create_rectangle(rectangle_x1 + 65, rectangle_y1, rectangle_x2 - 65, rectangle_y2, fill='white')
def draw_ammo(posx,posy):
    rectangle_x1 = posx
    rectangle_x2 = posx + 150
    rectangle_y1 = posy
    rectangle_y2 = posy - 80
    draw.create_rectangle(rectangle_x1, rectangle_y1, rectangle_x2, rectangle_y2, fill='yellow')
def draw_fuel(posx,posy):
    image_path = "C:/Users/andri/Desktop/Fuel.jpg"
    image = Image.open(image_path)

    # Resize the image
    new_width = 150
    new_height = 150
    resized_image = image.resize((new_width, new_height), Image.Resampling.LANCZOS)

    # Convert the image to PhotoImage
    photo = ImageTk.PhotoImage(resized_image)

    # Add the image to the Canvas at the specified position
    draw.create_image(posx, posy, anchor=tft.NW, image=photo)

    # Keep a reference to avoid garbage collection
    draw.image = photo
def draw_table():
    # global fuel
    # delete_sqare(130,170,400,340,'black')
    # draw.create_line(130, 200 - 30, 130, 220 + 3, fill='white', width='3')
    draw.create_rectangle(90,180,380,220,outline = 'white',width ='2')
    draw.create_rectangle(90,220,380,260,outline = 'white',width ='2')
    draw.create_rectangle(90, 260, 380, 300, outline='white',width ='2')
    draw.create_rectangle(90, 300, 380, 340, outline='white',width ='2')
    draw.create_rectangle(90, 340, 380, 380, outline='white', width='2')
    draw_text(200, 200, 'Score: ' + str(score), 'white')
    # draw_text(230,200,,'white')

    if(fuel>=70):
        draw_text(200, 240, 'Fuel: ' + str(round(fuel, 2)) + '%', '#00FF00')
    elif(fuel<70 and fuel>=50):
        draw_text(200, 240, 'Fuel: ' + str(round(fuel, 2)) + '%', 'yellow')
    elif(fuel<50 and fuel>=30):
        draw_text(200, 240, 'Fuel: ' + str(round(fuel, 2)) + '%', '#FF8000')
    else:
        draw_text(200, 240, 'Fuel: ' + str(round(fuel, 2)) + '%', 'red')

    draw_text(220, 280, 'Speed: ' + str(round(speed,2)) + ' km/h', 'white')
    if(health>=80):
        draw_text(200, 320, 'Health: ' + str(health) + '%', '#00FF00')
    elif(health>=60 and health<80):
        draw_text(200, 320, 'Health: ' + str(health) + '%', 'yellow')
    elif(health>=40 and health<60):
        draw_text(200, 320, 'Health: ' + str(health) + '%', '#FF8000')
    elif(health<40):
        draw_text(200, 320, 'Health: ' + str(health) + '%', 'red')

    if(ammo_amount >= 70):
        draw_text(200, 360, 'Ammo: ' + str(ammo_amount), '#00FF00')
    elif (ammo_amount >= 50 and ammo_amount < 70):
        draw_text(200, 360, 'Ammo: ' + str(ammo_amount), 'yellow')
    elif (ammo_amount >= 30 and ammo_amount < 50):
        draw_text(200, 360, 'Ammo: ' + str(ammo_amount), '#FF8000')
    elif (ammo_amount < 30):
        draw_text(200, 360, 'Ammo: ' + str(ammo_amount), 'red')

    if(speed>=3000):
        draw_text(screen_width/2-60, 400, 'Hyperdrive activated', '#008CFF')
        draw_text(screen_width/2, 480, 'press "H" ', '#008CFF')
draw_table()
def draw_bullet(posx,posy):
    draw.create_line(posx,posy,posx,posy+10,fill ='yellow',width = '5')
def draw_booster(posx,posy):
    pol_x1 = posx+100
    pol_x2 = posx
    pol_x3 = posx+100
    pol_x4 = posx
    pol_y1 = posy
    pol_y2 = posy+50
    pol_y3 = posy+50
    pol_y4 = posy+100
    draw.create_oval(posx,posy,posx+100,posy+100,fill = 'blue')
    # draw.create_line(pol_x1,pol_y1,pol_x2,pol_y2,fill = 'yellow',width = '3')
    draw.create_polygon(pol_x1,pol_y1,pol_x2,pol_y2,pol_x3,pol_y3,pol_x4,pol_y4,outline = 'yellow',fill = 'yellow')
def speed_efect(posx,posy,color):
    x1 = posx
    x2 = posx
    y1 = posy
    y2 = posy+30
    draw.create_line(x1,y1,x2,y2,fill = color,width = '2')

def check_collision(object_target_x1,object_target_x2,object_target_y,object_entiny_x1,object_entiny_x2,object_entiny_y,object_type):
    global cord_y_fuel
    global cord_y_health
    global cord_y_enemy
    global cord_y_booster
    global cord_y_ammo
    global bullet_posy

    global cord_x_fuel
    global cord_x_health
    global cord_x_enemy
    global cord_x_booster
    global cord_x_ammo

    global screen_height
    global health
    global speed
    global chance
    global score
    global ammo_amount
    global health_consumtion
    if(object_target_x1+50 >= object_entiny_x1 and object_target_x2 <= object_entiny_x2 or  object_target_x1+50 >= object_entiny_x1-50 and object_target_x2-50 <= object_entiny_x2+50):
        if(object_target_y <= object_entiny_y):
            if(object_type == 'fuel'):
                score+=10
                cord_y_fuel = 0
                cord_x_fuel = random.randint(0,screen_width/4)
                global fuel
                audio_thread = threading.Thread(target=sfx_fuel_pick)
                audio_thread.daemon = True
                audio_thread.start()

                if(fuel<90):
                    fuel+=10

            elif(object_type == 'asteroid'):
                if(health<=100 and health>0):
                    health-=10
            elif(object_type == 'health'):
                cord_y_health = 0
                score+=10
                cord_x_health = random.randint(0, screen_width / 4)
                if (health <= 90):
                    audio_thread = threading.Thread(target=sfx_health_plus)
                    audio_thread.daemon = True
                    audio_thread.start()
                    health += 10
            elif(object_type == 'enemy'):
                if (health <= 100 and health > 0):
                    audio_thread = threading.Thread(target=sfx_hit)
                    audio_thread.daemon = True
                    audio_thread.start()
                    cord_x_enemy = random.randint(0, screen_width / 4)
                    cord_y_enemy = 0
                    health-=health_consumtion
                    speed -= 100
            elif(object_type == 'bullet'):
                score+=300
                cord_y_enemy = 0
                cord_x_enemy = random.randint(0, screen_width / 4)
                bullet_posy = 0
            elif(object_type == 'booster'):
                cord_x_booster = random.randint(0, screen_width / 4)
                score+=500
                cord_y_booster = 0
                speed+=200
                chance = random.randint(0, 1000)
                audio_thread = threading.Thread(target=sfx_booster_pick)
                audio_thread.daemon = True
                audio_thread.start()
            elif(object_type == 'ammo'):
                cord_x_ammo = random.randint(0, screen_width / 4)
                score += 100
                cord_y_ammo = 0
                ammo_amount +=10
                audio_thread = threading.Thread(target=sfx_ammo_pick)
                audio_thread.daemon = True
                audio_thread.start()
def game_over(text):
    global game_over_flag
    game_over_flag = 1
    draw.delete("all")
    draw_text(screen_width/2,screen_height/2,'Game Over','red')
    draw_text(screen_width/2,screen_height/2+40,text,'red')
    draw_text(screen_width/2,screen_height/2+80,'press F to retry','red')
    sfx_thread = threading.Thread(target=sfx_engine_stop)
    sfx_thread.daemon = True
    sfx_thread.start()
def global_change_bg():
    for i in range(0,255):
        draw.config(bg=rgb_to_hex(i,i,i))
        time.sleep(0.01)
def game_win():
    draw.delete("all")
    global start_prog
    if(start_prog == 0):
        bg_thread = threading.Thread(target=global_change_bg)
        bg_thread.daemon = True
        bg_thread.start()
        start_prog = 1

    draw_text(screen_width/2,screen_height/2,'You win!','#00FF00')
    draw_text(screen_width / 2, screen_height / 2+30, 'Score :'+str(score), '#00FF00')
    draw_text(screen_width / 2-50, screen_height / 2+60, 'Press F to play again ', '#00FF00')
    draw_text(screen_width / 2 - 50, screen_height / 2 + 90, 'or', '#00FF00')
    draw_text(screen_width / 2 - 50, screen_height / 2 + 120, 'press ESC to close game', '#00FF00')
    sfx_thread = threading.Thread(target=sfx_game_win)
    sfx_thread.daemon = True
    sfx_thread.start()
def draw_settings(event):
    global mode
    global fuel_consumption
    global start_flag
    global settings_flag
    global health_consumtion
    settings_flag =1
    start_flag = 2
    draw.delete('all')
    if(mode == 0):
        draw_text(screen_width/2,screen_height/2,'Game mode - Easy','#00FF00')
        draw_text(screen_width/2,screen_height/2+25,'Damage -20Hp','#00FF00')
        draw_text(screen_width/2,screen_height/2+50,'Fuel consumption x1','#00FF00')

        fuel_consumption = 100000
        health_consumtion = 20
    elif(mode == 1):
        draw_text(screen_width / 2, screen_height / 2, 'Game mode - Normal', '#FF8C00')
        draw_text(screen_width / 2, screen_height / 2+25, 'Fuel consumption x2', '#FF8C00')
        draw_text(screen_width / 2, screen_height / 2+50, 'Damage -30Hp', '#FF8C00')

        fuel_consumption = 50000
        health_consumtion = 30
    elif(mode == 2):
        draw_text(screen_width / 2, screen_height / 2, 'Game mode - Hard', '#FF0000')
        draw_text(screen_width / 2, screen_height / 2+25, 'Fuel consumtion x10', '#FF0000')
        draw_text(screen_width / 2, screen_height / 2+50, 'Damage -45Hp', '#FF0000')

        fuel_consumption = 10000
        health_consumtion = 45
    else:
        mode = 0
    draw_text(screen_width / 2, screen_height / 2+75,'Press "Space" to exit','#FFFFFF')

def game_continue(event):
    global game_over_flag
    global score
    global fuel
    global health
    global speed
    global start_prog
    global ammo_amount
    if(health <= 0 or fuel <= 0 or game_over_flag == 1):
        start_prog = 0
        draw.config(bg='#000000')
        game_over_flag = 0
        score = 0
        fuel = 100.0
        health = 100.0
        speed = 0
        ammo_amount = 100
# Функция для обновления положения космического корабля
def update():
    global game_start
    global start_flag

    # draw_asteroid(100,100)
    if(start_flag == 1):
        if(game_over_flag ==0):
            speed_up('i')
            draw_spaceship(posx, posy)
            draw_table()
    elif(start_flag == 0):
        draw_main_menu()
    elif(start_flag == 2):
        draw_settings('i')
    root.after(1, update)

# Функции для изменения скорости и позиции
def speed_up(event):
    global speed
    global fuel
    global cord_x_fuel
    global cord_y_fuel
    global health
    global cord_x_health
    global cord_y_health
    global cord_x_enemy
    global cord_y_enemy
    global bullet_flag
    global bullet_posx
    global bullet_posy
    global cord_x_booster
    global cord_y_booster
    global cord_x_ammo
    global cord_y_ammo
    global chance
    global ammo_amount
    global fuel_consumption

    ammo_x = cord_x_ammo
    ammo_y = cord_y_ammo
    health_x = cord_x_health
    health_y = cord_y_health
    fuel_x = cord_x_fuel
    fuel_y = cord_y_fuel
    booster_x = cord_x_booster
    booster_y = cord_y_booster
    enemy_x = cord_x_enemy
    enemy_y = cord_y_enemy
    draw.delete("all")

    cord_y_enemy += round(speed / 500)
    draw_enemy(enemy_x,enemy_y)
    check_collision(posx, posx + 80, posy, enemy_x, enemy_x + 200, enemy_y, 'enemy')

    if (ammo_amount <= 90):
        cord_y_ammo += round(speed / 100)
        draw_ammo(ammo_x, ammo_y)
        check_collision(posx, posx + 80, posy, ammo_x, ammo_x + 200, ammo_y, 'ammo')
        if (cord_y_ammo >= screen_height):
            cord_y_ammo = 0
            cord_x_ammo = random.randint(0, screen_width)
    if(chance == 999):
        cord_y_booster += round(speed / 100)
        draw_booster(booster_x, booster_y)
        check_collision(posx,posx+80,posy,booster_x,booster_x+150,booster_y,'booster')
        if(cord_y_booster>= screen_height):
            cord_y_booster = 0
            cord_x_booster = random.randint(0, screen_width / 4)
            chance = random.randint(0, 1000)
    else:
        chance = random.randint(0, 1000)

    if (cord_y_enemy >= screen_height):
        cord_y_enemy = 0
        cord_x_enemy = random.randint(0, screen_width)

    if(health<=90):
        cord_y_health += round(speed / 100)
        draw_firstaid(health_x,health_y)
        check_collision(posx, posx + 80, posy, health_x, health_x + 200, health_y, 'health')
        if (cord_y_health >= screen_height):
            cord_y_health = 0
            cord_x_health = random.randint(0, screen_width)
    if(health<=0):
        game_over('Your spaceship destroyed')

    if (fuel <= 90):
        cord_y_fuel+=round(speed/100)
        draw_fuel(fuel_x, fuel_y)
        check_collision(posx,posx+80, posy, fuel_x, fuel_x+200,fuel_y, 'fuel')
        if(cord_y_fuel>=screen_height):
            cord_y_fuel = screen_height/4
            cord_x_fuel = random.randint(0,screen_width)


    if(fuel>0):
        fuel -= speed/fuel_consumption
        speed += 0.1
    else:
        if(speed<= 0):

            game_over('run out of fuel')

        speed-=1
    for i in range(0,round(speed/100)):
        speed_efect(random.randint(0,screen_width), random.randint(0,screen_height),'white')
        speed_efect(random.randint(0, screen_width), random.randint(0, screen_height),'white')
        speed_efect(random.randint(0, screen_width), random.randint(0, screen_height),'white')
    if(bullet_flag ==1):
        if(bullet_posy <= 0):
            bulet_flag = 0
        else:
            bullet_posy-=1+round(speed/100)
            draw_bullet(bullet_posx, bullet_posy)
            check_collision(enemy_x, enemy_x +100, enemy_y+20, bullet_posx, bullet_posx + 200, bullet_posy, 'bullet')

            # check_collision(bullet_posx,bullet_posy,bullet_posx,enemy_x,enemy_y,'bullet')

def speed_down(event):
    global speed
    global settings_flag
    global mode
    if(settings_flag == 0):
        speed -= 10
    else:
        if(mode<=2):
            mode+=1
def go_right(event):
    global posx
    posx += 50

def go_left(event):
    global posx
    posx -= 50

# def go_up(event):
#     global posy
#     posy -= 5

# def go_down(event):
#     global posy
#     posy += 5
def shoot(event):
    global bullet_flag
    global bullet_posx
    global bullet_posy
    global ammo_amount
    # global posx
    # global posy
    if(ammo_amount>0):
        bullet_posx = posx
        bullet_posy = posy
        bullet_flag = 1
        ammo_amount-=1
def hyperdrive(event):
    global speed
    global game_over_flag
    if(speed >=3000):
        game_over_flag = 1
        game_win()
def stop(event):
    root.destroy()
# Привязка клавиш к функциям
root.bind("<w>", speed_up)
root.bind("<s>", speed_down)
root.bind("<a>", go_left)
root.bind("<d>", go_right)
root.bind("<Escape>",stop)
root.bind("<f>",game_continue)
root.bind("<q>",shoot)
root.bind("<h>",hyperdrive)
root.bind("<space>",start)
root.bind("<p>",draw_settings)
# Запуск обновления и главного цикла приложения
update()
root.mainloop()
