def on_a_pressed():
    global Selected_Mech_Number
    Selected_Mech_Number += 1
    MechPlayer.set_image(Mech_Images[Selected_Mech_Number])
    if Selected_Mech_Number > len(Mech_Images) - 1:
        Selected_Mech_Number = 0
        MechPlayer.set_image(Mech_Images[Selected_Mech_Number])
controller.A.on_event(ControllerButtonEvent.PRESSED, on_a_pressed)

def on_create_renderable(screen2):
    if MechSelection == True:
        images.print(screen, Mech_Names[Selected_Mech_Number], 1, 1, 0)
        images.print(screen,
            "[" + Mech_Ranks[Selected_Mech_Number] + "]",
            1,
            9,
            color.parse_color_string("#000000"))
        screen2.draw_rect(1, 80, 130, 38, 1)
spriteutils.create_renderable(99, on_create_renderable)

"""

"#000000",

"#f5edba",

"#9d303b",

"#d26471",

"#e4943a",

"#c0c741",

"#647d34",

"#34859d",

"#17434b",

"#7ec4c1",

"#584563",

"#8c8fae",

"#3e2137",

"#d79b7d",

"#9a6348",

"#1f0e1c"

"""
MechSelection = False
Selected_Mech_Number = 0
MechPlayer: Sprite = None
Mech_Images: List[Image] = []
Mech_Images = [transformSprites.scale2x(img("""
        . . . . . . . . . . . . . . . . 
            . . . . . . . . . . . . . . . . 
            . . . . . . . . . . . . . . . . 
            . . . . 7 7 7 7 7 7 7 . . . . . 
            . . . 7 7 7 7 4 4 7 7 7 . . . . 
            . . . 8 8 7 7 4 4 7 7 8 . . . . 
            . . f 8 8 8 8 e e 7 8 8 f . . . 
            . . f 8 8 8 8 8 8 8 8 8 f . . . 
            . . f . . . 8 8 8 . . . f . . . 
            . . f a a . 8 8 8 . . . f a a . 
            . . . . . 8 7 8 8 7 . . . . . . 
            . . . . 8 7 . . . 8 7 . . . . . 
            . . 8 8 7 . . . . . 8 7 . . . . 
            . . 8 7 . . . . . . . 8 7 . . . 
            . . 8 7 . . . . . . . 8 7 . . . 
            . . a b . . . . . . . a b . . .
    """)),
    transformSprites.scale2x(img("""
        . . . . . . . . . . . . . . . . 
            . . . f f c . . . . . f f c . . 
            . . . f . 5 5 5 5 5 . f . . . . 
            . . . f 5 5 5 5 5 5 5 f . . . . 
            . . . 5 5 5 4 4 4 4 5 5 . . . . 
            . . . a a 5 5 4 4 5 5 b . . . . 
            . . f a a 6 6 4 4 5 6 b f . . . 
            . . f a 6 6 6 6 6 6 b b f . . . 
            . . f . . . 6 6 6 . . . f . . . 
            . . f c c . 6 6 6 . . . f c c . 
            . . . . . 6 5 6 6 5 . . . . . . 
            . . . 6 6 5 . . . 6 5 . . . . . 
            . . 6 6 5 . . . . . 6 5 . . . . 
            . . 6 5 . . . . . . . 6 5 . . . 
            . . 6 5 . . . . . . . 6 5 . . . 
            . a a b b . . . . . a a b b . .
    """)),
    transformSprites.scale2x(img("""
        . . . . . . . . . . . . . . . . 
            . . . f f f . . f f f . . . . . 
            . . . f 3 f 3 9 9 3 f . . . . . 
            . . . f 2 f 3 1 1 3 f . . . . . 
            . . . f 2 f 2 9 9 3 f . . . . . 
            . . . f . f f f f f f . . . . . 
            . . . . . . 3 3 3 . . . . . . . 
            . . f f f f 3 3 3 f f f f f . . 
            . . f 3 2 f 2 3 3 3 f 3 2 f . . 
            . . f 3 2 f 2 2 3 3 f 3 2 f . . 
            . . f 3 3 9 1 2 2 2 f 3 3 9 1 . 
            . . f f f f f f f f f f f . . . 
            . . . . . f 3 f f 3 f . . . . . 
            . . . . . f 2 f f 2 f . . . . . 
            . . . . . f f f f f f . . . . . 
            . . . . . . f . . f . . . . . .
    """)),
    transformSprites.scale2x(img("""
        . . . . . . . . . . . . . . . . 
            . . . . . . . . . . . . . . . . 
            . . 9 9 . . . . . . 9 9 . . . . 
            . . 9 7 7 . . . . 7 7 9 . . . . 
            . . . 7 7 a b b b 7 7 . . . . . 
            . . . . a b 4 4 b b . . . . . . 
            . . . . a b 4 4 b b . . . . . . 
            . . . 7 7 c e e c 7 7 . . . . . 
            . 9 7 7 7 c c c c 7 7 7 9 . . . 
            . 9 . . . . c c . . . . 9 . . . 
            . f 9 . c 7 7 9 9 c . . f 9 . . 
            . f f f f c 7 9 c c . . f f f f 
            . . . . c . 7 9 . c . . . . . . 
            . . 8 c c . . . . c c 9 . . . . 
            . 8 7 c . . . . . . c 7 9 . . . 
            . . c c c . . . . c c c . . . .
    """)),
    transformSprites.scale2x(img("""
        . . . . . b 1 . . b 1 . . . . . 
            . . . . . . b 1 1 1 . . . . . . 
            2 2 3 3 . . b 1 3 1 . 2 2 3 3 . 
            a 1 1 1 c c a 1 4 1 c b 1 1 1 . 
            a 1 c 1 c c a 1 2 1 c b 1 c 1 . 
            . . c . . . a 1 1 1 . . . c . . 
            . . c . . . . 2 2 . . . . c . . 
            . . c a 4 . a 3 3 a . . . c a 4 
            . . . . . . a 2 2 a . . . . . . 
            . . . . . a 1 1 1 1 a . . . . . 
            . . . . a 1 . . . b 1 a . . . . 
            . . . c 1 1 . . . . b 1 1 . . . 
            . . . c 1 1 . . . . b 1 1 . . . 
            . . . c 1 1 . . . . b 1 1 . . . 
            . . . a b 1 . . . . a b 1 . . . 
            . . . a a b b . . . a a b b . .
    """))]
Mech_Ranks = ["Common", "Rare", "Epic", "Epic", "Legendary"]
Mech_Ranks_Colors = ["#c0c741", "#c0c741", "Epic", "Epic", "Legendary"]
Mech_Names = ["Osus Mortem",
    "Citerius Mortem",
    "Funem Offensus",
    "Multi Aes",
    "Fortis Validus"]
Mech_Moves = ["Beam",
    "Shot",
    "Snipe",
    "Stomp",
    "Shred",
    "Crush",
    "Slice",
    "Missile Explosion",
    "Remote Implosion",
    "Disintegration",
    "Emulsion Canon",
    "Spike Canon",
    "Laser",
    "Double Laser",
    "Tear Down",
    "Ruin",
    "Dismantle",
    "Demolish",
    "Wire Trap",
    "Electric Burst",
    "Quick Elimination",
    "Missile Barrage"]
Move_Powers = [20,
    10,
    30,
    15,
    35,
    20,
    10,
    55,
    105,
    75,
    60,
    85,
    25,
    45,
    90,
    30,
    20,
    10,
    40,
    70,
    90,
    100]
MechPlayer = sprites.create(Mech_Images[0], SpriteKind.player)
MechPlayer.set_position(21, 61)
Selected_Mech_Number = 0
MechSelection = True