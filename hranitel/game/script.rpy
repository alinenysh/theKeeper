# The script of the game goes in this file.

define h = Character("Хранитель", color="#592a61")
define p = Character("Попутчица", color="#b7b6be")
define v = Character("Водитель", color="#2a6143")
define g = Character("Парень", color="#4a6671")

default poput_good = False
default taxi_good = False
default poput_done = False
default taxi_done = False

screen map_choose():
    add "images/map.jpg"
    imagemap:
        ground "images/map.jpg"
        hotspot (857, 513, 215, 142) action Jump("taxi") tooltip "Таксиста, рутинно выполняющий свою работу" sensitive taxi_done == False
        hotspot (687, 258, 78, 129) action Jump("companion") tooltip "Девушку, бродящую по трассе" sensitive poput_done == False

        $ tooltip = GetTooltip()
        if tooltip:
            text "[tooltip]" xalign 0.5 yalign 0.5
    
screen pop_up(t):
    frame:
        xpadding 40
        ypadding 100
        xalign 0.5
        yalign 0.5
        text t

image car_miganie:
    "Car light off.png"
    pause 0.5
    "Car light.png" with dissolve
    pause 0.3
    "Car light off.png" 
    pause 0.2
    "Car light.png" with dissolve
    pause 0.2
    repeat

label start: #prolog
    "В уголке вселенной существует пространство..."
    scene keeper introduction
    with dissolve
    "Где некое существо, именуемое как Хранитель, наблюдает."
    "А наблюдает он за миром людей."
    "За их страхами, отчаянием, горем и смертью..."
    scene keeper map
    h "Посмотрим, что же там происходит."
    scene keeper map hand
    "Взмахом руки перед существом появилось карта, где его слуги исполняли волю хозяина."
    jump subordinates

label subordinates:
    # $if poput_done and taxi_done: renpy.jump("reflex") #тоже работает
    if poput_done and taxi_done:
        jump reflex
    "Взор хранителя упал на:"
    scene map
    call screen map_choose with dissolve

label companion:
    scene poput introduction
    show fx
    with pixellate
    "Где-то на Капчагайской трассе..."
    p "Эх, домой бы..."
    hide fx with dissolve
    window hide
    show screen pop_up("Ваша цель дойти до дома!") with easeinbottom
    pause
    hide screen pop_up with dissolve
    p "Хмм, нужно поймать попутку."
    scene bg road
    show poput stay
    menu:
        p "Что попробовать сегодня?"
        "Поймать такси":
            jump catch_taxi
        "Выйти на дорогу":
            jump to_road
        "Стоять на месте":
            jump stay

label catch_taxi:
    show car
    show poput catch
    "Увидев приближающуюся машину девушка подняла руку."
    scene bg pullover car window
    "Машина остановилась. Водитель опустил окно."
    scene bg pullover car 
    show driver pullover friendly with dissolve
    v "Девушка, вам куда?"
    show poput pullover with easeinright
    p "Город А."
    v "Ладно, довезу вас. Садитесь!"
    p "Спасибо."
    scene black
    show text "Как только девушка села, машина тронулась." with dissolve
    pause 5
    hide text
    # желательно звук вставить (движок машины)
    scene bg car
    show driver neutral
    show poput neutral
    with fade
    "Водитель периодически поглядывал в зеркало, отмечая потрепанную одежду девушки."
    "Любопытство съедало его. Кто она? Что здесь делает?"
    show driver talk
    v "Так вы едете в город А, да? Далековато отсюда. Да и купальный сезон закончился. Что привело вас сюда?"
    jump choice

label to_road:
    hide poput
    show car
    show poput to_road
    "Увидев приближающуюся машину девушка вышла на дорогу."
    show car near
    "Машина резко остановилась." #звук бииип машины
    scene bg pullover car window
    "Водитель опустил окно."
    scene bg pullover car
    show driver pullover angry with dissolve
    v "ТЫ ЧТО ДУРА?!"
    show poput pullover with easeinright
    p "Извините, мне надо доехать до дома, можете отвезти до города А?"
    "Недовольно посмотрев, мужчина заметил потрепатанную одежду,"
    show driver pullover pity
    "..ненадолго задумался и сжалился."
    v "Что за молодежь пошла, ладно, садись."
    p "Спасибо."
    scene black
    pause 2 #желательно звук открывающейся двери
    scene bg car
    show driver talk
    show poput neutral 
    with fade
    v "Так вы едете в город А, да? Далековато отсюда. Да и купальный сезон закончился. Что привело вас сюда?"
    jump choice

label stay:
    show car
    "Увидев приближающуюся машину девушка решила бездействовать."
    "Машина начала замедляться, пока вовсе не остановилась."
    scene bg pullover car window
    "Водитель опустил окно."
    scene bg pullover car 
    show driver pullover friendly with dissolve
    v "Девушка, с вами все нормально? Что вы здесь делаете?"
    show poput pullover with easeinright
    p "Мне нужно в город А. Подвезете?"
    v "Далековато, но не оставлять же вас здесь. Садитесь!"
    scene black
    show text "Как только девушка села, машина тронулась." with dissolve
    pause 5
    hide text
    scene bg car
    show driver neutral
    show poput neutral
    with fade
    "Водитель тут же начал расспрашивать девушку."
    show driver talk
    v "Так с вами все в порядке? Купальный сезон вроде как уже закончился. Что вы здесь делаете?"
    jump choice
        

label choice:
    show poput youknoow
    show driver neutral
    p "Понимаете.."
    menu:
        "Рассказать всю правду":
            jump truth
        "Притвориться нормальной":
            jump pretend
        "Угрожать":
            jump threaten

label truth:
    show poput nomood
    "Собравшись с мыслями девушка приступила к рассказу."
    show poput youknoow
    p "Эх, с чего бы начать…"
    menu:
        "Рассказать…"
        "Подробно":
            jump getout
        "Кратко":
            jump believed
    return

label believed:

    "Девушка собралась с духом и заговорила твердо."
    p "Эх, с чего бы начать…"
    p "Я возвращалась домой по этой трассе. Вечер, да еще и ливень. Водитель не справился с управлением. Все случилось быстро. Сначала удар, боль. А потом пустота."
    p "Очнулась на том же месте. Никого рядом не было. Но было сильное желание добраться домой. Это чувство будто тяжелым грузом засело у меня в сердце."
    v "Так Вы попали в аварию?! Тогда нам срочно необходимо в больницу"
    "жаль, что в больницу мне надо было еще в n-году …когда я умерла"
    p "Нет-нет, ничего серьезного, просто “чуть-чуть поспала”"
    v "Это может быть сейчас вам нормально, но вам нужно провериться, всё отдыхайте не разговаривайте, я отвезу вас в больницу в Вашем городе."
    "Девушка кивнула и отвернулась к окну. Водитель больше не задавал вопросов. Оставшийся путь прошел в тишине."
    "Машина въехала в город. Девушка попросила остановить у окраны города."
    p "Спасибо. Я… я сама дальше."
    v "Ну смотрите, раз говорите что сами дойдете до помощи…"
    # [Выход  из машины(Открытие двери, топ по траве, уезжающая машина)]
    "Девушка осталась одна на пустой улице."
    jump rest


label getout:
    "Девушка замялась, подбирая слова. Голос дрожал, она будто сама не верила в то, что говорит."
    p "Это случилось в n-м году. Я возвращалась домой. Ливень, туман и  трасса скользкая. Водитель не справился с управлением. Внезапно удар, боль, а потом тишина."
    p "Очнулась я на том же месте. Никого не было. Только внутри... чувство, что мне срочно надо домой. Будто камень на сердце."
    p "Пыталась словить машину. Один остановился, видя в каком я состоянии предложил плед. А плед...  прошел сквозь меня и упал на землю."
    p "Пока я осознала что происходит, водителя уже не было. Таких ситуации было много. Люди сразу пугались и уехжали не оглядываясь."
    p "А теперь почти никто не останавливается. Говорят, слух пошел... про призрака на трассе."
    "Девушка замолчала и отвела взгляд. В салоне повисла тишина. Водитель слушал и хмурился. История звучала бредово, но слишком... жутко."
    v "Так... погоди. Ты хочешь сказать, что ты..."
    "Водитель сбросил газ. Машина замедлилась. Он покосился на дверь, потом на девушку."
    v "Слушай, мне это не нравится. Выходи."
    p "Но..."
    v "Выходи, сказал! Мне не надо таких проблем."
    "Машина остановилась. Водитель ждал, сжимая руль."
    jump threaten


label threaten:
    show poput coldly
    "Девушка подняла глаза. В них больше не было растерянности - только холод и пустота."
    show poput coldly talk
    show driver scared #!
    p "Понимаете… мне нужно доехать до дома."
    "Водитель в шоке от такой перемены. Минуту назад мялась, а теперь смотрела так , что мурашки по коже."
    show driver worried
    show poput coldly
    v "Слушай, ты меня пугаешь. Выходи, по-хорошему прошу."
    show poput coldly talk
    p "Не выйду"
    v "Та-…"
    show driver scared
    show poput approached #!
    show car_miganie
    "Терпение призрака закончилось. В машине замигал свет, стало заметно холоднее. Сама же девушка резко приблизилась к водителю."
    p "Без. Вопросов. Для вашего же блага советую вам молча довезти меня. Иначе…"
    hide car_miganie
    menu:
        "Вам же будет хуже":
            jump car_crash
        "Я вас убью":
            jump scared

label car_crash:
    $ poput_done = True
    show driver worried
    v "Ты сумасшедшая?! Я сейчас же остановлюсь и ты выходишь, больная!"
    p "Эх, как жаль… Я ведь предупреждала."
    show driver crash
    "Машина начала набирать скорость. Водитель со всей силы нажал тормоз, но ничего не происходило."
    v "ХВАТИТ! ЧТО ТЫ ДЕЛАЕШЬ?! ОСТАНОВИСЬ, МЫ РАЗОБЬЕМСЯ!"
    "Призрак молча смотрел на испуганные глаза водителя. Её лицо оставалось спокойным."
    v "ОСТАВЬ РУЛЬ В ПОКОЕ!"
    scene black with dissolve
    #Резкий звук — вжууух… потом глухой удар — бам об дерево.
    #тишина
    #Скрип открывающейся двери. 
    scene bg car crash
    "Девушка вышла из искореженной машины. Водитель остался внутри, без сознания, но живой."
    show poput car crash
    p "Эх, домой бы…"
    "Девушка подняла голову к звездам и растворилась в ночи."
    scene black with dissolve
    show screen pop_up("Хранитель доволен") with easeinbottom
    pause
    hide screen pop_up with pixellate
    h "Хорошо… Тут всё в порядке."
    h "Посмотрим дальше."
    jump subordinates


label scared:
    "Глаза водителя испуганно расширились, руки крепче взяли руль."
    show driver obosralsya #!
    v "Да-да, конечно. Простите…"
    show poput idle
    "Оставшийся путь прошел в молчании."
    scene black
    show text "Они доехали, девушка вышла." with dissolve
    pause 5
    hide text
    scene bg pullover car window with dissolve
    "Ноги коснулись асфальта. Тяжесть в груди исчезла."
    jump rest

label pretend:
    "Девушка на мгновение замялась, но быстро взяла себя в руки и попыталась изобразить “расслабленность”."
    show poput talk
    p "Понимаете... да просто путешествую."
    p "Люблю дорогу. Ночную, тихую. А купальный сезон... кому он нужен? Лучше смотреть на звезды с обочины."
    show poput neutral
    "Ее голос звучал ровно, слишком спокойно для продрогшей девушки на пустой трассе."
    show driver chuckle
    v "Хм, смотреть на звезды? Одна? Не боитесь?"
    show driver neutral
    # show poput talk smile #!
    p "А чего бояться?"
    "Легкая, почти призрачная улыбка скользнула по её лицу."
    p "Здесь тихо. Машины редко ходят. А если кто и останавливается... ну, вы же остановились."
    show poput idle
    show driver smug
    "Водитель хмыкнул, но вопросов пока задавать не стал. В салоне повисла пауза. Девушка сидела неподвижно, глядела в окно, и не дышала. Совсем."
    show driver neutral
    "Машина ехала по трассе. Водитель уже забыл про ее странности , но тут заметил на дороге темную фигуру."
    "На обочине стоял парень и махал рукой."
    show driver talk
    v "О, еще один. Подсадим? Не бросать же."
    show driver neutral
    show guy buttoned #!
    "Парень сел на Переднее сиденье рядом с водителем."
    show guy side chuckle
    g "Спасибо, мужик!"
    show guy back
    g "Ой, Это Ваша дочь?"
    show driver chuckle
    v "Нет, тоже подобрал, я сегодня на благотворительном настроении."
    show guy side chuckle
    show driver smug
    g "Ха-ха это точно."
    show guy back hi
    g "Привет! Тоже в город? А я на автобус опоздал. Везет мне сегодня."
    show poput smilenod #!
    "Девушка кивнула и слегка улыбнулась."
    show guy back
    g "Чего такая тихая ? Устала?"
    # show poput talk smile
    p "Есть немного. Дорога длинная."
    show poput neutral
    show driver chuckle
    show guy side
    v "Она у нас звездами любется. На трассе ночевала." 
    show guy side chuckle
    g "{b}Хех, {/b}понятно."
    show guy teplo #! 
    "Парень усмехнулся и потер замерзшие руки."
    g "Ну, теперь в тепле поедем. Красота!"
    show poput nomood:
        linear .25 blur 5
        linear 3 blur 0
    "Девушка нахмурилась. Ей не понравилось, что водитель рассказывает про нее незнакомцу. Взгляд стал холоднее."
    show poput idle with dissolve
    "Она отвернулась к окну, но в салоне будто стало на пару градусов ниже."
    menu:
        "Начать милую беседу (подавить эмоции и быть нормальной)":
            jump talk
        "Тихо убить парня и таксиста (Пусть знают, с кем связались)":
            jump darkness
    
label talk:
    "Девушка глубоко вздохнула. Не время срываться. Она повернулась к парню и улыбнулась."
    #show poput talk smile
    p "Замерз? Бывает. Дорога длинная."
    show guy back
    g "Ага . Ты чего на трассе одна делала?"
    p "Путешествую. Люблю ночную дорогу."
    g "Круто! А я на заводе работаю , скукота."
    show guy side
    show driver talk
    v "Ох, завод это опасно… Знал человека что на заводе такое вытворил…"
    show poput smilenod
    "Девушка кивала, спокойно слушала их болтовню."
    scene black
    show text "20 минут спустя" with dissolve
    pause
    hide text
    scene bg car
    show poput neutral
    show guy neutral
    show driver neutral
    with fade
    "Машина въехала в город. Свет фонарей поглотил салон машины."
    show driver talk
    v "Ну, приехали . Вам где?"
    # show poput talk smile
    p "Здесь. Спасибо"
    scene black
    "Девушка вышла. Ноги коснулись асфальта. Тяжесть в груди исчезла."
    scene bg pullover car
    show guy bye #!
    show driver pullover friendly
    show poput pullover
    g "Бывай!"
    jump rest

label darkness:
    $ poput_done = True
    'Девушка сидела молча. Слова водителя всё еще звенели в голове. "Звездами любуется. На трассе ночевала."'
    "В салоне резко похолодало. Парень съежился."
    g "Че-то холодно... печку бы..."
    v "Да включена. Странно..."
    "Девушка медленно наклонилась к переднем сидениям. Глаза почернели."
    p "Холодно? Я согрею."
    "Она коснулась щеки парня. Он дернулся, хотел крикнуть, но из горла вырвался только хрип. Кожа посерела на глазах."
    show driver worried
    v "Эй!.."
    "Водитель рванул дверь — бесполезно. Ремень сдавил грудь, прижал к сиденью."
    p "(на ухо) Ты так любил рассказывать про меня... Теперь я расскажу про тебя. Никому."
    "Ладонь легла на лоб. Водитель дернулся и затих."
    "Девушка вышла из машины. Тела застыли внутри. Она захлопнула дверь и пошла в темноту."
    scene black
    show text "Все мертвы." with dissolve
    pause
    hide text
    show screen pop_up("Хранитель доволен") with easeinbottom
    pause
    hide screen pop_up with pixellate
    h "Превосходно, что там дальше?"
    jump subordinates

label rest:
    $ poput_good = True
    $ poput_done = True
    scene bg pullover
    show poput pullover
    with dissolve
    "Машина уехала. В темноте блеснули глаза."
    show pullover keeper with dissolve
    h "Отпустила? Почему?"
    p "Они не виноваты. Я устала от смертей."
    scene fadeaway #!
    "Не объясняясь дальше, девушка подняла голову к небу, улыбнулась и исчезла."
    scene black
    show text "Душа упокоилась." with dissolve
    pause
    hide text
    h "Никогда не думал что сам это скажу, но реально, что за молодежь пошла."
    show screen pop_up("Хранитель не доволен") with easeinbottom
    pause
    hide screen pop_up with pixellate
    h "Ладно.. Посмотрим дальше."
    jump subordinates

label taxi:
    "taxist"
    $taxi_done = True
    jump subordinates



label reflex:
    h "Ох, на сегодня хватит"
    h "Я думаю.."
    if poput_good and taxi_good:
        jump nedovolen
    elif poput_good or taxi_good:
        jump neutral
    else:
        jump dovolen
    return

label nedovolen:
    "встает с кресла и идет сам терроризировать людей"
    scene black
    show text "Плохая концовка" with dissolve
    pause
    hide text

label neutral:
    "встает с кресла и идет терроризировать своих подопечных"
    scene black
    show text "Нейтральная концовка" with dissolve
    pause
    hide text

label dovolen:
    "остается дальше ликовать"
    scene black
    show text "Хорошая концовка" with dissolve
    pause
    hide text
