"""
Functions used by the Game class to retrieve relevant data
"""

from time import sleep
import numpy as np
from PIL import ImageGrab
import screen_coords
import ocr
import game_assets
import mk_functions

def get_round() -> str:
    """Gets the current game round"""
    screen_capture = ImageGrab.grab(bbox=screen_coords.ROUND_POS.get_coords())
    # image_path = "Screenshot_20240804-081612.png"
    # from PIL import Image
    # image = Image.open(image_path)
    # screen_capture = image.crop(box=(552, 2, 806, 56))

    round_one = screen_capture.crop(screen_coords.ROUND_POS_ONE.get_coords())
    game_round: str = ocr.get_text_from_image(image=round_one, scale=0, whitelist=ocr.ROUND_WHITELIST)
    if game_round in game_assets.ROUNDS:
        print("1"+game_round)
        return game_round

    round_two = screen_capture.crop(screen_coords.ROUND_POS_TWO.get_coords())
    game_round: str = ocr.get_text_from_image(image=round_two, scale=0, whitelist=ocr.ROUND_WHITELIST)
    if game_round in game_assets.ROUNDS:
        print("2"+game_round)
        return game_round

    return "999-999"

# def check_encounter_round() -> list[str]:
#     """Get the game round list by checking round text for encounter add rounds"""
#     round_list: list = []
#     mk_functions.left_click(screen_coords.ENCOUNTER_OPEN_LOC.get_coords())
#     sleep(0.7)
#     for positions in screen_coords.ROUND_ENCOUNTER_ICON_POS:
#         mk_functions.left_click(positions[0].get_coords())
#         round_message: str = ocr.get_text(
#             screenxy=positions[1].get_coords(),
#             scale=3,
#             psm=7,
#             whitelist=(ocr.ALPHABET_WHITELIST + " "),
#         )
#         if any(keyword in round_message for keyword in ["Carousel"]):
#             round_list.append("carousel")
#         elif any(keyword in round_message for keyword in ["Get pulled into an Encounter"]):
#             round_list.append("encounter")
#         elif any(keyword in round_message for keyword in ["Krugs", "Murk Wolves", "Raptors", "Elder Dragon"]):
#             round_list.append("pve")
#         else:
#             round_list.append("pvp")
#     mk_functions.left_click(screen_coords.ENCOUNTER_CLOSE_LOC.get_coords())
#     return round_list


# def check_round_details_opened() -> bool:
#     """Check shop are able to open"""
#     shop_opened_color = [134, 94, 28]
#     shop_closed_color = [28, 34, 40]
#     pixel_x, pixel_y = screen_coords.OPEN_SHOP_LOC.get_coords()
#     shop_color = np.array(ImageGrab.grab(bbox=(pixel_x, pixel_y, pixel_x, pixel_y)))
#     shop_opened = True
#     shop_closed = True
#     for c1, c2 in zip(shop_opened_color, shop_color):
#         if abs(c1 - c2) > 5:
#             shop_opened = False
#             break
#     for c1, c2 in zip(shop_closed_color, shop_color):
#         if abs(c1 - c2) > 5:
#             shop_closed = False
#             break
#     return shop_opened or shop_closed


def check_shop_availible() -> bool:
    """Check shop are able to open"""
    shop_opened_color = [134, 94, 28]
    shop_closed_color = [28, 34, 40]
    pixel_x, pixel_y = screen_coords.OPEN_SHOP_LOC.get_coords()
    shop_color = np.array(ImageGrab.grab(bbox=(pixel_x, pixel_y, pixel_x, pixel_y)))
    shop_opened = True
    shop_closed = True
    for c1, c2 in zip(shop_opened_color, shop_color):
        if abs(c1 - c2) > 5:
            shop_opened = False
            break
    for c1, c2 in zip(shop_closed_color, shop_color):
        if abs(c1 - c2) > 5:
            shop_closed = False
            break
    return shop_opened or shop_closed


def check_shop_opened() -> bool:
    """Check shop are shown"""
    print("Checking shop opened")
    result = ocr.get_text(screenxy=screen_coords.REROLL_SHOP_TEXT_POS.get_coords(), scale=1, psm=7)
    print(f"check shop opened result: {result}")
    if "Reroll" in result:
        print("Shop is opened")
        return True
    print("Shop not detected or unexpected OCR result.")
    return False


def pickup_items() -> None:  # Refacor this function to make it more clear whats happening
    """Picks up items from the board after PVP round"""
    mk_functions.left_click(screen_coords.DEFAULT_LOC.get_coords())
    for index, coords in enumerate(screen_coords.ITEM_PICKUP_LOC):
        mk_functions.left_click(coords.get_coords())
        if index == 7:  # Don't need to sleep on final click
            return
        if index == 0:
            sleep(1.2)
        if index % 2 == 0:
            sleep(2)
        else:
            sleep(1.2)


def get_champ_carousel(tft_round: str) -> None:
    """Gets a champion from the carousel"""
    while tft_round == get_round():
        mk_functions.left_click(screen_coords.CAROUSEL_LOC.get_coords())
        sleep(0.7)
    sleep(3)


def check_alive() -> bool:    # Refactor this function to use API
    """Checks the screen to see if player is still alive"""
    return ocr.get_text(screenxy=screen_coords.EXIT_NOW_POS.get_coords(), scale=3, psm=7) != 'EXIT NOW'


def exit_game() -> None:
    """Exits the game"""
    mk_functions.left_click(screen_coords.EXIT_NOW_LOC.get_coords())


def default_pos() -> None:
    """Moves the mouse to a default position to ensure no data is being blocked from OCR"""
    mk_functions.left_click(screen_coords.DEFAULT_LOC.get_coords())


def forfeit() -> None:
    """Forfeits the game"""
    mk_functions.left_click(screen_coords.SETTINGS_LOC.get_coords())
    sleep(0.1)
    if ocr.get_text(screen_coords.SETTINGS_MSG_POS.get_coords(),3,7,ocr.ALPHABET_WHITELIST) == "SETTINGS":
        mk_functions.left_click(screen_coords.SURRENDER_LOC.get_coords())
        sleep(0.1)
        if ocr.get_text(screen_coords.SURRENDER_MSG_POS.get_coords(),3,7,ocr.ALPHABET_WHITELIST) == "Surrender":
            mk_functions.left_click(screen_coords.SURRENDER_TWO_LOC.get_coords())
            sleep(1)
            return
        mk_functions.left_click(screen_coords.SETTINGS_EXIT_LOC.get_coords())
