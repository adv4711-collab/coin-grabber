@namespace
class SpriteKind:
    Coin = SpriteKind.create()

def on_overlap_tile(sprite, location):
    scene.camera_shake(3, 200)
    tiles.place_on_random_tile(sprite, assets.tile("""
        tile1
        """))
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile0
        """),
    on_overlap_tile)

def on_up_pressed():
    playerSprite.y += -16
    playerSprite.set_image(img("""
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
        """))
controller.up.on_event(ControllerButtonEvent.PRESSED, on_up_pressed)

def on_on_overlap(sprite2, otherSprite):
    otherSprite.destroy()
    music.play(music.melody_playable(music.ba_ding),
        music.PlaybackMode.UNTIL_DONE)
    info.change_score_by(1)
sprites.on_overlap(SpriteKind.player, SpriteKind.Coin, on_on_overlap)

def on_on_destroyed(sprite3):
    global coinSprite
    sprite3.start_effect(effects.spray, 500)
    coinSprite = sprites.create(img("""
            . . . b b . . .
            . . b 5 5 b . .
            . b 5 1 d 5 b .
            . b 5 1 3 5 b .
            . c d 1 3 5 c .
            . c d d 1 5 c .
            . . f d d f . .
            . . . f f . . .
            """),
        SpriteKind.Coin)
sprites.on_destroyed(SpriteKind.Coin, on_on_destroyed)

def on_left_pressed():
    playerSprite.x += -16
    playerSprite.set_image(img("""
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
        """))
controller.left.on_event(ControllerButtonEvent.PRESSED, on_left_pressed)

def on_on_created(sprite4):
    tiles.place_on_random_tile(sprite4, assets.tile("""
        tile2
        """))
    sprite4.lifespan = 2000
sprites.on_created(SpriteKind.Coin, on_on_created)

def on_right_pressed():
    playerSprite.x += 16
    playerSprite.set_image(img("""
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
        """))
controller.right.on_event(ControllerButtonEvent.PRESSED, on_right_pressed)

def on_down_pressed():
    playerSprite.y += 16
    playerSprite.set_image(img("""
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
        """))
controller.down.on_event(ControllerButtonEvent.PRESSED, on_down_pressed)

coinSprite: Sprite = None
playerSprite: Sprite = None
info.start_countdown(12)
scene.set_background_color(9)
tiles.set_current_tilemap(tilemap("""
    level2
    """))
info.set_score(0)
playerSprite = sprites.create(img("""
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
        """),
    SpriteKind.player)
scene.camera_follow_sprite(playerSprite)
playerSprite.set_stay_in_screen(True)
tiles.place_on_random_tile(playerSprite, assets.tile("""
    tile1
    """))
coinSprite = sprites.create(img("""
        . . . b b . . .
        . . b 5 5 b . .
        . b 5 1 d 5 b .
        . b 5 1 3 5 b .
        . c d 1 3 5 c .
        . c d d 1 5 c .
        . . f d d f . .
        . . . f f . . .
        """),
    SpriteKind.Coin)
tiles.place_on_random_tile(coinSprite, assets.tile("""
    tile2
    """))

def on_forever():
    coinSprite.say_text(coinSprite.lifespan)
forever(on_forever)

