# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define e = Character("Eileen")

default good = 0
default bad = 0

# The game starts here.

label start: #prolog

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    "Происходит пролог"
    "kijiujuij"
    "В уголке вселенной существует пространство, где некое существо, именуемое как Хранитель, наблюдает."
    
    "А наблюдает он за миром людей."
    "За их страхами, отчаянием, горем и смертью... "

    menu:
        "Путь А":
            jump taxi
        "Путь Б":
            jump companion

    return

label companion:

    "Вы решаете.."

    menu:
        "Поймать такси":
            jump catch_taxi
        "Выйти на дорогу":
            jump to_road
        "Стоять на месте":
            jump stay

label catch_taxi:
    "Вы садитесь в такси"
    menu:
        "Рассказать всю правду":
            jump truth
        "Притвориться нормальной":
            jump pretend
        "Угрожать":
            jump threaten

label threaten:
    "Вы решаете угрожать"




    
    menu:
        "Давайте без вопросов, иначе.."
        "Вам же будет хуже":
            jump will_get_worse
        "Я вас убью":
            jump will_kill


label will_get_worse:
    "Вжух и бам и парамбамбам"
    jump car_crash

label car_crash:
    $ bad += 1
    "Машина разбилась"

label will_kill:
    "Водитель больше не задает вопросов и отвозит нас"
    jump rest

label rest:
    $ good += 1
    "упокоились"
    "А может и нет"

    "Супер текст в конце"

    "ИЗМЕНЕНИЕ АЛТИЫНЫН"



