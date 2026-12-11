input.onLogoEvent(TouchButtonEvent.Pressed, function () {
    puntos = 0
    basic.showNumber(puntos)
    music.play(music.tonePlayable(262, music.beat(BeatFraction.Whole)), music.PlaybackMode.UntilDone)
})
input.onButtonPressed(Button.A, function () {
    puntos += 1
    basic.showNumber(puntos)
    if (puntos == 10) {
        basic.showIcon(IconNames.Yes)
    }
})
input.onButtonPressed(Button.B, function () {
    puntos += -1
    if (puntos < 0) {
        puntos = 0
    }
    basic.showNumber(puntos)
})
let puntos = 0
puntos = 0
basic.showNumber(puntos)
