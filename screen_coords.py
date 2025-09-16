"""
Contains static screen coordinates the bot uses
Screen coords for 1920x1080 screens
(x, y, x+w, y+h) for Vec4 locations, (x, y) for Vec2 locations
"""

from vec4 import Vec4, GameWindow
from vec2 import Vec2

HOMEPAGE_PLAYAGAIN_POS: Vec4 = Vec4(GameWindow(1475, 948, 1737, 985))#m

HOMEPAGE_PLAY_POS: list[Vec2, Vec4] = [Vec2(1617, 970), Vec4(GameWindow(1553, 951, 1684, 990))]#m

HOMEPAGE_NORMAL_POS: list[Vec2, Vec4] = [Vec2(244, 783), Vec4(GameWindow(171, 768, 323, 798))]#m
#for event mode block normal mode
HOMEPAGE_NORMAL1_POS: list[Vec2, Vec4] = [Vec2(670, 783), Vec4(GameWindow(590, 768, 753, 798))]#m

LOBBY_START_POS: list[Vec2, Vec4] = [Vec2(1617, 970), Vec4(GameWindow(1534, 951, 1703, 990))]#m

LOBBY_ACCEPT_POS: list[Vec2, Vec4] = [Vec2(957, 814), Vec4(GameWindow(860, 795, 1046, 834))]#m

VERSION_DIFF_POS: list[Vec2, Vec4] = [Vec2(1113, 674), Vec4(GameWindow(799, 333, 945, 366))]#m

LOBBY_NORMAL_POS: Vec4 = Vec4(GameWindow(361, 28, 552, 65))#m

LOADING_MSG_POS: Vec4 = Vec4(GameWindow(3, 1062, 53, 1076))#m

SELLING_LOC: Vec2 = Vec2(80,1000)#m

OPEN_SHOP_LOC: Vec2 = Vec2(1746,986)#m

REROLL_SHOP_TEXT_POS: Vec4 = Vec4(GameWindow(1740, 688, 1856, 728))#m

# SHOP_COLOR_LOC: list[Vec2] = [Vec2(0,0),Vec2(115,0),Vec2(224,0),Vec2(325,0),Vec2(422,0)]

BENCH_HEALTH_POS: list[Vec4] = [#m
    Vec4(GameWindow(301, 775, 424, 930)),
    Vec4(GameWindow(450, 775, 573, 930)),
    Vec4(GameWindow(592, 775, 715, 930)),
    Vec4(GameWindow(746, 775, 874, 930)),
    Vec4(GameWindow(892, 775, 1020, 930)),
    Vec4(GameWindow(1038, 775, 1179, 930)),
    Vec4(GameWindow(1185, 775, 1327, 930)),
    Vec4(GameWindow(1340, 775, 1480, 930)),
    Vec4(GameWindow(1490, 775, 1644, 930)),
]

ITEM_POS: list[list] = [
    [Vec2(273, 753), Vec4(GameWindow(373, 794, 611, 824))],
    [Vec2(348, 737), Vec4(GameWindow(451, 778, 689, 808))],
    [Vec2(289, 692), Vec4(GameWindow(391, 734, 629, 764))],
    [Vec2(356, 676), Vec4(GameWindow(458, 717, 696, 747))],
    [Vec2(307, 631), Vec4(GameWindow(410, 674, 648, 704))],
    [Vec2(323, 586), Vec4(GameWindow(422, 628, 658, 658))],
    [Vec2(407, 679), Vec4(GameWindow(507, 721, 745, 751))],
    [Vec2(379, 632), Vec4(GameWindow(482, 674, 721, 704))],
    [Vec2(396, 582), Vec4(GameWindow(497, 625, 735, 655))],
    [Vec2(457, 628), Vec4(GameWindow(559, 670, 797, 701))],
]

ROUND_POS: Vec4 = Vec4(GameWindow(552, 2, 806, 56))#m

ROUND_POS_ONE: Vec4 = Vec4(GameWindow(0, 0, 78, 40), use_screen_offset=False)#m

ROUND_POS_TWO: Vec4 = Vec4(GameWindow(89, 0, 168, 40), use_screen_offset=False)#m

# ROUND_POS_ONE_OPENED: Vec4 = Vec4(GameWindow(82, 16, 164, 54), use_screen_offset=False)#m

# ROUND_POS_TWO_OPENED: Vec4 = Vec4(GameWindow(169, 16, 250, 54), use_screen_offset=False)#m

ENCOUNTER_OPEN_LOC: Vec2 = Vec2(1393, 26)

ENCOUNTER_CLOSE_LOC: Vec2 = Vec2(1358, 50)

SHOP_POS: Vec4 = Vec4(GameWindow(254, 375, 1820, 414))#m

CHAMP_NAME_POS: list[Vec4] = [#m
    Vec4(GameWindow(0, 0, 236, 39), use_screen_offset=False),
    Vec4(GameWindow(333, 0, 569, 39), use_screen_offset=False),
    Vec4(GameWindow(665, 0, 901, 39), use_screen_offset=False),
    Vec4(GameWindow(998, 0, 1234, 39), use_screen_offset=False),
    Vec4(GameWindow(1330, 0, 1566, 39), use_screen_offset=False),
]

PANEL_NAME_LOC: Vec4 = Vec4(GameWindow(1541, 220, 1730, 254))#m

GOLD_POS: Vec4 = Vec4(GameWindow(1763, 932, 1872, 987))#m

ANVIL_MSG_POS: Vec4 = Vec4(GameWindow(979, 35, 1178, 71))#m

EXIT_NOW_POS: Vec4 = Vec4(GameWindow(907, 639, 1022, 664))#m

AUGMENT_POS: list[Vec4] = [#m#12
    Vec4(GameWindow(278, 493, 620, 526)),
    Vec4(GameWindow(793, 493, 1146, 526)),
    Vec4(GameWindow(1314, 493, 1672, 526)),
]

AUGMENT_LOC: list[Vec2] = [Vec2(444, 523), Vec2(964, 523), Vec2(1484, 523)]#m

AUGMENT_ROLL: list[Vec2] = [Vec2(444, 945), Vec2(964, 945), Vec2(1484, 945)]#m

VICTORY_POS: Vec4 = Vec4(GameWindow(906, 560, 1030, 587))

BUY_LOC: list[Vec2] = [#m
    Vec2(400, 215),
    Vec2(700, 215),
    Vec2(1000, 215),
    Vec2(1300, 215),
    Vec2(1700, 215),
]

ITEM_PICKUP_LOC: list[Vec2] = [#m
    Vec2(1630, 736),
    Vec2(352, 657),
    Vec2(1624, 582),
    Vec2(419, 523),
    Vec2(1611, 448),
    Vec2(649, 360),
    Vec2(1434, 301),
    Vec2(450, 233),
]

BENCH_LOC: list[Vec2] = [#m
    Vec2(369, 955),
    Vec2(515, 955),
    Vec2(663, 955),
    Vec2(811, 955),
    Vec2(958, 955),
    Vec2(1106, 955),
    Vec2(1253, 955),
    Vec2(1400, 955),
    Vec2(1549, 955),
]

# This list goes from bottom left (0) to top right (27)
BOARD_LOC: list[Vec2] = [#m
    Vec2(570, 794),
    Vec2(725, 794),
    Vec2(884, 794),
    Vec2(1040, 794),
    Vec2(1195, 794),
    Vec2(1354, 794),
    Vec2(1511, 794),
    Vec2(513, 691),
    Vec2(661, 691),
    Vec2(810, 691),
    Vec2(961, 691),
    Vec2(1110, 691),
    Vec2(1262, 691),
    Vec2(1411, 691),
    Vec2(600, 596),
    Vec2(745, 596),
    Vec2(890, 596),
    Vec2(1034, 596),
    Vec2(1177, 596),
    Vec2(1324, 596),
    Vec2(1466, 596),
    Vec2(546, 509),
    Vec2(683, 509),
    Vec2(821, 509),
    Vec2(965, 509),
    Vec2(1098, 509),
    Vec2(1238, 509),
    Vec2(1377, 509)
]

CAROUSEL_LOC: Vec2 = Vec2(991, 627)#m

EXIT_NOW_LOC: Vec2 = Vec2(964, 651)#m

LEVEL_POS: Vec4 = Vec4(GameWindow(186, 993, 242, 1035))#m

BUY_XP_LOC: Vec2 = Vec2(120, 962)#m

REROLL_POS: Vec2 = Vec2(1758, 697)#m

DEFAULT_LOC: Vec2 = Vec2(1329, 29)#m

HEALTH_TAB_POS: list[Vec2, Vec4] = [Vec2(1762, 69), Vec4(GameWindow(1651, 240, 1900, 290))]#m

HEALTH_POS: Vec4 = Vec4(GameWindow(1770, 177, 1833, 209))#m

SETTINGS_LOC: Vec2 = Vec2(1613, 61)#m

SETTINGS_MSG_POS: Vec4 = Vec4(GameWindow(370, 144, 579, 182))#m

SETTINGS_EXIT_LOC: Vec2 = Vec2(1537, 159)#m

SURRENDER_MSG_POS: Vec4 = Vec4(GameWindow(843, 335, 990, 365))#m

SURRENDER_LOC: Vec2 = Vec2(1388, 918)#m

SURRENDER_TWO_LOC: Vec2 = Vec2(1114, 672)#m
