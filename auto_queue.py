"""
Handles getting into a game
"""

from time import sleep
import ocr
import mk_functions
import screen_coords


def check_homepage() -> bool:
    """Check TFT has loged in and loaded successfully"""
    return (
        ocr.get_text(
            screen_coords.HOMEPAGE_PLAY_POS[1].get_coords(),
            scale=3,
            psm=7,
            whitelist=ocr.ALPHABET_WHITELIST,
        )
        == "PLAY"
    )


def play_again() -> bool:
    """Check TFT has loged in and loaded successfully"""
    mk_functions.left_click(screen_coords.LOBBY_START_POS[0].get_coords())


def create_lobby() -> bool:
    """Create lobby"""
    while True:
        print("  Creating lobby")
        while (
            not ocr.get_text(
                screen_coords.HOMEPAGE_NORMAL_POS[1].get_coords(),
                scale=3,
                psm=7,
                whitelist=ocr.ALPHABET_WHITELIST,
            )
            == "NORMAL"
            and not ocr.get_text(
                screen_coords.HOMEPAGE_NORMAL1_POS[1].get_coords(),
                scale=3,
                psm=7,
                whitelist=ocr.ALPHABET_WHITELIST,
            )
            == "NORMAL"
        ):
            mk_functions.left_click(screen_coords.HOMEPAGE_PLAY_POS[0].get_coords())
            sleep(1)
        if (
            ocr.get_text(
                screen_coords.HOMEPAGE_NORMAL_POS[1].get_coords(),
                scale=3,
                psm=7,
                whitelist=ocr.ALPHABET_WHITELIST,
            )
            == "NORMAL"
        ):
            mk_functions.left_click(screen_coords.HOMEPAGE_NORMAL_POS[0].get_coords())
        else:
            mk_functions.left_click(screen_coords.HOMEPAGE_NORMAL1_POS[0].get_coords())
        sleep(3)
        return True


def start_queue() -> bool:
    """Starts queue"""
    while (
        ocr.get_text(
            screen_coords.LOBBY_START_POS[1].get_coords(),
            scale=3,
            psm=7,
            whitelist=ocr.ALPHABET_WHITELIST,
        )
        == "START"
    ):
        print("  Starting queue")
        mk_functions.left_click(screen_coords.LOBBY_START_POS[0].get_coords())
    return True


def accept_queue() -> bool:
    """Accepts the queue"""
    while (
        ocr.get_text(
            screen_coords.LOBBY_ACCEPT_POS[1].get_coords(),
            scale=3,
            psm=7,
            whitelist=ocr.ALPHABET_WHITELIST,
        )
        == "ACCEPT"
    ):
        mk_functions.left_click(screen_coords.LOBBY_ACCEPT_POS[0].get_coords())


def skip_version_msg() -> bool:
    """Accepts the queue"""
    mk_functions.left_click(screen_coords.VERSION_DIFF_POS[0].get_coords())
    sleep(2)


# pylint: disable=too-many-return-statements
def check_game_state() -> str:
    """Checks to see if we are in a game"""
    if (
        ocr.get_text(
            screen_coords.HOMEPAGE_PLAYAGAIN_POS.get_coords(),
            3,
            7,
            whitelist=ocr.ALPHABET_WHITELIST,
        )
        == "PLAYAGAIN"
    ):
        return "Endgame"
    if (
        ocr.get_text(
            screen_coords.HOMEPAGE_PLAY_POS[1].get_coords(),
            3,
            7,
            whitelist=ocr.ALPHABET_WHITELIST,
        )
        == "PLAY"
    ):
        return "None"
    if (
        ocr.get_text(
            screen_coords.VERSION_DIFF_POS[1].get_coords(),
            3,
            7,
            whitelist=ocr.ALPHABET_WHITELIST,
        )
        == "VERSION"
    ):
        return "Version"
    if (
        ocr.get_text(
            screen_coords.LOBBY_START_POS[1].get_coords(),
            3,
            7,
            whitelist=ocr.ALPHABET_WHITELIST,
        )
        == "START"
    ):
        return "Lobby"
    if (
        ocr.get_text(
            screen_coords.LOBBY_ACCEPT_POS[1].get_coords(),
            3,
            7,
            whitelist=ocr.ALPHABET_WHITELIST,
        )
        == "ACCEPT"
    ):
        return "ReadyCheck"
    if (
        ocr.get_text(
            screen_coords.LOBBY_NORMAL_POS.get_coords(),
            3,
            7,
            whitelist=ocr.ALPHABET_WHITELIST,
        )
        == "NORMAL"
    ):
        return "Matchmaking"
    if (
        ocr.get_text(
            screen_coords.LOADING_MSG_POS.get_coords(),
            3,
            7,
            whitelist=ocr.ALPHABET_WHITELIST,
        )
        == "Android"
    ):
        return "InProgress"
    return "Unknown"


def queue() -> None:
    """Function that handles getting into a game"""
    print("\n[Auto Queue]")
    while state := check_game_state():
        if state == "None":
            create_lobby()
        elif state == "Endgame":
            play_again()
        elif state == "Lobby":
            start_queue()
        elif state == "ReadyCheck":
            accept_queue()
            print("  Accepting")
        elif state == "Matchmaking":  # Didnt found accept button then check in queue
            continue
        elif state == "Version":
            skip_version_msg()
        elif state == "InProgress":
            print("  Loading screen")
            return
