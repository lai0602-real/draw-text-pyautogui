import freetype
import pyautogui
import time

START_WAIT = 1

# FONT = "/Users/lai0602/Documents/snake-game/arial.ttf"
# FONT = "/Users/lai0602/Library/Fonts/FiraCodeNerdFont-Light.ttf"
# FONT = "/Users/lai0602/Library/Fonts/MinecraftRegular-Bmg3.otf"
FONT = "/System/Library/Fonts/Supplemental/Songti.ttc"

SCALE = 0.02

def drawOutline(face, character, offset_x=500, offset_y=500):
    face.set_char_size(48*64)
    face.load_char(character)
    outline = face.glyph.outline

    points = outline.points
    tags = outline.tags
    contours = outline.contours

    start = 0
    for end in contours:
        first_pt = points[start]
        pyautogui.moveTo(offset_x + first_pt[0]*SCALE, offset_y - first_pt[1]*SCALE)
        
        for i in range(start + 1, end + 1):
            curr_pt = points[i]
            pyautogui.dragTo(offset_x + curr_pt[0]*SCALE, offset_y - curr_pt[1]*SCALE, button='left', duration=0.01)

        pyautogui.dragTo(offset_x + first_pt[0]*SCALE, offset_y - first_pt[1]*SCALE, button='left', duration=0.01)
        start = end + 1
    pyautogui.moveTo(offset_x + 48, offset_y)

def drawText(s):
    for char in s:
        drawOutline(face, char, pyautogui.position().x, pyautogui.position().y)

while True:
    TEXT = input("text to draw: ")
    # TEXT = "wow u draw great! <3"
    try:
        face = freetype.Face(FONT)
        for i in range(START_WAIT):
            print(f"starting in {START_WAIT-i}...")
            time.sleep(1)
        drawText(TEXT)
    except Exception as e:
        print("Error:", e)
    