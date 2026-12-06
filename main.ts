namespace SpriteKind {
    export const Coin = SpriteKind.create()
}

scene.onOverlapTile(SpriteKind.Player, assets.tile`
        myTile0
        `, function on_overlap_tile(sprite: Sprite, location: tiles.Location) {
    scene.cameraShake(3, 200)
    tiles.placeOnRandomTile(sprite, assets.tile`
        tile1
        `)
})
controller.up.onEvent(ControllerButtonEvent.Pressed, function on_up_pressed() {
    playerSprite.y += -16
    playerSprite.setImage(img`
        . . . . . . 5 . 5 . . . . . . .
        . . . . . f 5 5 5 f f . . . . .
        . . . . f 1 5 2 5 1 6 f . . . .
        . . . f 1 6 6 6 6 6 1 6 f . . .
        . . . f 6 6 f f f f 6 1 f . . .
        . . . f 6 f f d d f f 6 f . . .
        . . f 6 f d f d d f d f 6 f . .
        . . f 6 f d 3 d d 3 d f 6 f . .
        . . f 6 6 f d d d d f 6 6 f . .
        . f 6 6 f 3 f f f f 3 f 6 6 f .
        . . f f 3 3 5 3 3 5 3 d f f . .
        . . . f d f 3 5 5 3 f f d f . .
        . . . f d f 3 3 3 3 3 f f . . .
        . . . f f 3 5 3 3 5 3 3 f . . .
        . . . . f f f f f f f f f . . .
        . . . . . f f . . f f . . . . .
        `)
})
sprites.onOverlap(SpriteKind.Player, SpriteKind.Coin, function on_on_overlap(sprite2: Sprite, otherSprite: Sprite) {
    otherSprite.destroy()
    music.play(music.melodyPlayable(music.baDing), music.PlaybackMode.UntilDone)
    info.changeScoreBy(1)
})
sprites.onDestroyed(SpriteKind.Coin, function on_on_destroyed(sprite3: Sprite) {
    
    sprite3.startEffect(effects.spray, 500)
    coinSprite = sprites.create(img`
            . . . b b . . .
            . . b 5 5 b . .
            . b 5 1 d 5 b .
            . b 5 1 3 5 b .
            . c d 1 3 5 c .
            . c d d 1 5 c .
            . . f d d f . .
            . . . f f . . .
            `, SpriteKind.Coin)
})
controller.left.onEvent(ControllerButtonEvent.Pressed, function on_left_pressed() {
    playerSprite.x += -16
    playerSprite.setImage(img`
        . . . . . . . . . . . . . . . .
        . . . . . . . 5 . 5 . . . . . .
        . . . . . . f 5 5 5 f . . . . .
        . . . . . f 6 2 5 5 6 f . . . .
        . . . . f 6 6 6 6 1 6 6 f . . .
        . . . . f 6 6 6 6 6 1 6 f . . .
        . . . . f d f d 6 6 6 1 f . . .
        . . . . f d f d 6 6 6 6 f f . .
        . . . . f d 3 d d 6 6 6 f 6 f .
        . . . . . f d d d f f 6 f f . .
        . . . . . . f f 3 3 f f 6 6 f .
        . . . . . f d d d d f f f f . .
        . . . . . f d d d f 3 f . . . .
        . . . . . . f f f d 5 3 f . . .
        . . . . . f f f 3 3 f f . . . .
        . . . . . f f f f f f f . . . .
        `)
})
sprites.onCreated(SpriteKind.Coin, function on_on_created(sprite4: Sprite) {
    tiles.placeOnRandomTile(sprite4, assets.tile`
        tile2
        `)
    sprite4.lifespan = 2000
})
controller.right.onEvent(ControllerButtonEvent.Pressed, function on_right_pressed() {
    playerSprite.x += 16
    playerSprite.setImage(img`
        . . . . . . . . . . . . . . . .
        . . . . . . 5 . 5 . . . . . . .
        . . . . . f 5 5 5 f . . . . . .
        . . . . f 6 5 5 2 6 f . . . . .
        . . . f 6 6 1 6 6 6 6 f . . . .
        . . . f 6 1 6 6 6 6 6 f . . . .
        . . . f 1 6 6 6 d f d f . . . .
        . . f f 6 6 6 6 d f d f . . . .
        . f 6 f 6 6 6 d d 3 d f . . . .
        . . f f 6 f f d d d f . . . . .
        . f 6 6 f f 3 3 f f . . . . . .
        . . f f f d d 3 3 5 f . . . . .
        . . . f d d f 3 3 3 f . . . . .
        . . . . f f f 5 3 f . . . . . .
        . . . . . f 3 3 3 3 f . . . . .
        . . . . . f f f f f . . . . . .
        `)
})
controller.down.onEvent(ControllerButtonEvent.Pressed, function on_down_pressed() {
    playerSprite.y += 16
    playerSprite.setImage(img`
        . . . . . . 5 . 5 . . . . . . .
        . . . . . f 5 5 5 f f . . . . .
        . . . . f 1 5 2 5 1 6 f . . . .
        . . . f 1 6 6 6 6 6 1 6 f . . .
        . . . f 6 6 f f f f 6 1 f . . .
        . . . f 6 f f d d f f 6 f . . .
        . . f 6 f d f d d f d f 6 f . .
        . . f 6 f d 3 d d 3 d f 6 f . .
        . . f 6 6 f d d d d f 6 6 f . .
        . f 6 6 f 3 f f f f 3 f 6 6 f .
        . . f f 3 3 5 3 3 5 3 d f f . .
        . . . f d f 3 5 5 3 f f d f . .
        . . . f d f 3 3 3 3 3 f f . . .
        . . . f f 3 5 3 3 5 3 3 f . . .
        . . . . f f f f f f f f f . . .
        . . . . . f f . . f f . . . . .
        `)
})
let coinSprite : Sprite = null
let playerSprite : Sprite = null
info.startCountdown(12)
scene.setBackgroundColor(9)
tiles.setCurrentTilemap(tilemap`
    level2
    `)
info.setScore(0)
playerSprite = sprites.create(img`
        . . . . . . 5 . 5 . . . . . . .
        . . . . . f 5 5 5 f f . . . . .
        . . . . f 1 5 2 5 1 6 f . . . .
        . . . f 1 6 6 6 6 6 1 6 f . . .
        . . . f 6 6 f f f f 6 1 f . . .
        . . . f 6 f f d d f f 6 f . . .
        . . f 6 f d f d d f d f 6 f . .
        . . f 6 f d 3 d d 3 d f 6 f . .
        . . f 6 6 f d d d d f 6 6 f . .
        . f 6 6 f 3 f f f f 3 f 6 6 f .
        . . f f d 3 5 3 3 5 3 d f f . .
        . . f d d f 3 5 5 3 f d d f . .
        . . . f f 3 3 3 3 3 3 f f . . .
        . . . f 3 3 5 3 3 5 3 3 f . . .
        . . . f f f f f f f f f f . . .
        . . . . . f f . . f f . . . . .
        `, SpriteKind.Player)
scene.cameraFollowSprite(playerSprite)
playerSprite.setStayInScreen(true)
tiles.placeOnRandomTile(playerSprite, assets.tile`
    tile1
    `)
coinSprite = sprites.create(img`
        . . . b b . . .
        . . b 5 5 b . .
        . b 5 1 d 5 b .
        . b 5 1 3 5 b .
        . c d 1 3 5 c .
        . c d d 1 5 c .
        . . f d d f . .
        . . . f f . . .
        `, SpriteKind.Coin)
tiles.placeOnRandomTile(coinSprite, assets.tile`
    tile2
    `)
forever(function on_forever() {
    coinSprite.sayText(coinSprite.lifespan)
})
