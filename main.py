def on_logo_pressed():
    global puntos
    puntos = 0
    basic.show_number(puntos)
    music.play(music.tone_playable(262, music.beat(BeatFraction.WHOLE)),
        music.PlaybackMode.UNTIL_DONE)
input.on_logo_event(TouchButtonEvent.PRESSED, on_logo_pressed)

def on_button_pressed_a():
    global puntos
    puntos += 1
    basic.show_number(puntos)
    if puntos == 10:
        basic.show_icon(IconNames.YES)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    global puntos
    puntos += -1
    if puntos < 0:
        puntos = 0
    basic.show_number(puntos)
input.on_button_pressed(Button.B, on_button_pressed_b)

puntos = 0
puntos = 0
basic.show_number(puntos)