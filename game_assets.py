"""
Contains static item & champion data
"""

BASIC_ITEM: set[str] = {"BFSword","ChainVest","GiantsBelt","NeedlesslyLargeRod",
                            "NegatronCloak","RecurveBow","SparringGloves","Spatula",
                            "TearoftheGoddess"}

COMBINED_ITEMS: set[str] = {"AdaptiveHelm","ArchangelsStaff","Bloodthirster","BlueBuff",
                            "BrambleVest","Crownguard","Deathblade","DragonsClaw",
                            "EdgeofNight","EldritchEmblem","Evenshroud","FaerieEmblem",
                            "FrostEmblem","GargoyleStoneplate","GiantSlayer","Guardbreaker",
                            "GuinsoosRageblade","HandofJustice","HextechGunblade","HoneymancyEmblem",
                            "InfinityEdge","IonicSpark","JeweledGauntlet","LastWhisper",
                            "Morellonomicon","NashorsTooth","PortalEmblem","ProtectorsVow",
                            "PyroEmblem","Quicksilver","RabadonsDeathcap","RedBuff",
                            "Redemption","RunaansHurricane","SpearofShojin","StatikkShiv",
                            "SteadfastHeart","SteraksGage","SugarcraftEmblem","SunfireCape",
                            "TacticiansCrown","ThiefsGloves","TitansResolve","WarmogsArmor",
                            "WitchcraftEmblem"}

SUPPORT_ITEM: set[str] = {"AccomplicesGloves","AegisoftheLegion","BansheesVeil","ChaliceofPower",
                            "CrestofCinders","LocketoftheIronSolari","NeedlesslyBigGem","ObsidianCleaver",
                            "RanduinsOmen","ShroudofStillness","VirtueoftheMartyr","ZekesHerald",
                            "Zephyr","ZzRotPortal"}

NON_CRAFTABLE_ITEMS: set[str] = {"ArcanaEmblem","BastionEmblem","Blasteremblem","ChronoEmblem",
                                    "HunterEmblem","IncantorEmblem","MageEmblem","MultistrikerEmblem",
                                    "Preserveremblem","ScholarEmblem","ShapeshifterEmblem","VanguardEmblem",
                                    "WarriorEmblem"}

ORNN_ITEMS: set[str] = {"AnimaVisage","BlacksmithsGloves","DeathfireGrasp","DeathsDefiance",
                        "DiamondHands","EternalWinter","GamblersBlade","GoldCollector",
                        "GoldmancersStaff","Hullcrusher","InfinityForce","Manazane",
                        "MogulsMail","Rocket-PropelledFist","SnipersFocus","TrickstersGlass",
                        "ZhonyasParadox"}

ITEMS: set[str] = BASIC_ITEM.union(COMBINED_ITEMS).union(SUPPORT_ITEM).union(NON_CRAFTABLE_ITEMS).union(ORNN_ITEMS)

CHAMPIONS: dict[str, dict[str, int]] = {
    "Akali": {"Gold": 2, "Board Size": 1,"Trait1":"Quickstriker","Trait2":"Rebel","Trait3":""},
    "Ambessa": {"Gold": 4, "Board Size": 1,"Trait1":"Quickstriker","Trait2":"Conqueror","Trait3":"Emissary"},
    "Amumu": {"Gold": 1, "Board Size": 1,"Trait1":"Watcher","Trait2":"Automata","Trait3":""},
    "Blitzcrank": {"Gold": 3, "Board Size": 1,"Trait1":"Dominator","Trait2":"Automata","Trait3":""},
    "Caitlyn": {"Gold": 5, "Board Size": 1,"Trait1":"Sniper","Trait2":"Enforcer","Trait3":""},
    "Camille": {"Gold": 2, "Board Size": 1,"Trait1":"Ambusher","Trait2":"Enforcer","Trait3":""},
    "Cassiopeia": {"Gold": 3, "Board Size": 1,"Trait1":"Dominator","Trait2":"BlackRose","Trait3":""},
    "Corki": {"Gold": 4, "Board Size": 1,"Trait1":"Artillerist","Trait2":"Scrap","Trait3":""},
    "Darius": {"Gold": 1, "Board Size": 1,"Trait1":"Watcher","Trait2":"Conqueror","Trait3":""},
    "Draven": {"Gold": 1, "Board Size": 1,"Trait1":"PitFighter","Trait2":"Conqueror","Trait3":""},
    "DrMundo": {"Gold": 4, "Board Size": 1,"Trait1":"Dominator","Trait2":"Experiment","Trait3":""},
    "Ekko": {"Gold": 4, "Board Size": 1,"Trait1":"Ambusher","Trait2":"Scrap","Trait3":"Firelight"},
    "Elise": {"Gold": 4, "Board Size": 1,"Trait1":"Bruiser","Trait2":"FormSwapper","Trait3":"BlackRose"},
    "Ezreal": {"Gold": 3, "Board Size": 1,"Trait1":"Artillerist","Trait2":"Rebel","Trait3":"Academy"},
    "Gangplank": {"Gold": 3, "Board Size": 1,"Trait1":"PitFighter","Trait2":"FormSwapper","Trait3":"Scrap"},
    "Garen": {"Gold": 4, "Board Size": 1,"Trait1":"Watcher","Trait2":"Emissary","Trait3":""},
    "Heimerdinger": {"Gold": 4, "Board Size": 1,"Trait1":"Visionary","Trait2":"Academy","Trait3":""},
    "Illaoi": {"Gold": 4, "Board Size": 1,"Trait1":"Sentinel","Trait2":"Rebel","Trait3":""},
    "Irelia": {"Gold": 1, "Board Size": 1,"Trait1":"Sentinel","Trait2":"Rebel","Trait3":""},
    "Jayce": {"Gold": 5, "Board Size": 1,"Trait1":"FormSwapper","Trait2":"Academy","Trait3":""},
    "Jinx": {"Gold": 5, "Board Size": 1,"Trait1":"Ambusher","Trait2":"Rebel","Trait3":""},
    "KogMaw": {"Gold": 3, "Board Size": 1,"Trait1":"Sniper","Trait2":"Automata","Trait3":""},
    "LeBlanc": {"Gold": 5, "Board Size": 1,"Trait1":"Sorcerer","Trait2":"BlackRose","Trait3":""},
    "Leona": {"Gold": 2, "Board Size": 1,"Trait1":"Sentinel","Trait2":"Academy","Trait3":""},
    "Loris": {"Gold": 3, "Board Size": 1,"Trait1":"Sentinel","Trait2":"Enforcer","Trait3":""},
    "Lux": {"Gold": 1, "Board Size": 1,"Trait1":"Sorcerer","Trait2":"Academy","Trait3":""},
    "Maddie": {"Gold": 1, "Board Size": 1,"Trait1":"Sniper","Trait2":"Enforcer","Trait3":""},
    "Malzahar": {"Gold": 5, "Board Size": 1,"Trait1":"Visionary","Trait2":"Automata","Trait3":""},
    "Mordekaiser": {"Gold": 5, "Board Size": 1,"Trait1":"Dominator","Trait2":"Conqueror","Trait3":""},
    "Morgana": {"Gold": 1, "Board Size": 1,"Trait1":"Visionary","Trait2":"BlackRose","Trait3":""},
    "Nami": {"Gold": 3, "Board Size": 1,"Trait1":"Sorcerer","Trait2":"Emissary","Trait3":""},
    "Nocturne": {"Gold": 2, "Board Size": 1,"Trait1":"Quickstriker","Trait2":"Automata","Trait3":""},
    "NunuWillump": {"Gold": 3, "Board Size": 1,"Trait1":"Visionary","Trait2":"Bruiser","Trait3":"Experiment"},
    "Powder": {"Gold": 1, "Board Size": 1,"Trait1":"Ambusher","Trait2":"Scrap","Trait3":"Family"},
    "Rell": {"Gold": 2, "Board Size": 1,"Trait1":"Visionary","Trait2":"Sentinel","Trait3":"Conqueror"},
    "RenataGlasc": {"Gold": 2, "Board Size": 1,"Trait1":"Visionary","Trait2":"ChemBaron","Trait3":""},
    "Renni": {"Gold": 3, "Board Size": 1,"Trait1":"Bruiser","Trait2":"ChemBaron","Trait3":""},
    "Rumble": {"Gold": 5, "Board Size": 1,"Trait1":"Sentinel","Trait2":"Scrap","Trait3":"JunkerKing"},
    "Scar": {"Gold": 3, "Board Size": 1,"Trait1":"Watcher","Trait2":"Firelight","Trait3":""},
    "Sett": {"Gold": 2, "Board Size": 1,"Trait1":"Bruiser","Trait2":"Rebel","Trait3":""},
    "Sevika": {"Gold": 5, "Board Size": 1,"Trait1":"PitFighter","Trait2":"ChemBaron","Trait3":"HighRoller"},
    "Silco": {"Gold": 4, "Board Size": 1,"Trait1":"Dominator","Trait2":"ChemBaron","Trait3":""},
    "Singed": {"Gold": 1, "Board Size": 1,"Trait1":"Sentinel","Trait2":"ChemBaron","Trait3":""},
    "Smeech": {"Gold": 3, "Board Size": 1,"Trait1":"Ambusher","Trait2":"ChemBaron","Trait3":""},
    "Steb": {"Gold": 1, "Board Size": 1,"Trait1":"Bruiser","Trait2":"Enforcer","Trait3":""},
    "Swain": {"Gold": 3, "Board Size": 1,"Trait1":"Sorcerer","Trait2":"FormSwapper","Trait3":"Conqueror"},
    "Tristana": {"Gold": 2, "Board Size": 1,"Trait1":"Artillerist","Trait2":"Emissary","Trait3":""},
    "Trundle": {"Gold": 1, "Board Size": 1,"Trait1":"Bruiser","Trait2":"Scrap","Trait3":""},
    "TwistedFate": {"Gold": 3, "Board Size": 1,"Trait1":"Quickstriker","Trait2":"Enforcer","Trait3":""},
    "Twitch": {"Gold": 4, "Board Size": 1,"Trait1":"Sniper","Trait2":"Experiment","Trait3":""},
    "Urgot": {"Gold": 2, "Board Size": 1,"Trait1":"Artillerist","Trait2":"PitFighter","Trait3":"Experiment"},
    "Vander": {"Gold": 2, "Board Size": 1,"Trait1":"Watcher","Trait2":"Family","Trait3":""},
    "Vex": {"Gold": 1, "Board Size": 1,"Trait1":"Visionary","Trait2":"Rebel","Trait3":""},
    "Vi": {"Gold": 4, "Board Size": 1,"Trait1":"PitFighter","Trait2":"Enforcer","Trait3":""},
    "Violet": {"Gold": 1, "Board Size": 1,"Trait1":"PitFighter","Trait2":"Family","Trait3":""},
    "Vladimir": {"Gold": 2, "Board Size": 1,"Trait1":"Watcher","Trait2":"Sorcerer","Trait3":"BlackRose"},
    "Zeri": {"Gold": 2, "Board Size": 1,"Trait1":"Sniper","Trait2":"Firelight","Trait3":""},
    "Ziggs": {"Gold": 2, "Board Size": 1,"Trait1":"Dominator","Trait2":"Scrap","Trait3":""},
    "Zoe": {"Gold": 4, "Board Size": 1,"Trait1":"Sorcerer","Trait2":"Rebel","Trait3":""},
    "Zyra": {"Gold": 1, "Board Size": 1,"Trait1":"Sorcerer","Trait2":"Experiment","Trait3":""}
}

ROUNDS: set[str] = {"1-1", "1-2", "1-3", "1-4",
                    "2-1", "2-2", "2-3", "2-4", "2-5", "2-6", "2-7", "2-8",
                    "3-1", "3-2", "3-3", "3-4", "3-5", "3-6", "3-7", "3-8",
                    "4-1", "4-2", "4-3", "4-4", "4-5", "4-6", "4-7", "4-8",
                    "5-1", "5-2", "5-3", "5-4", "5-5", "5-6", "5-7", "5-8",
                    "6-1", "6-2", "6-3", "6-4", "6-5", "6-6", "6-7", "6-8",
                    "7-1", "7-2", "7-3", "7-4", "7-5", "7-6", "7-7", "7-8"}

SECOND_ROUND: set[str] = {"1-2"}

CAROUSEL_ROUND: set[str] = {"1-1", "2-4", "3-4", "4-4", "5-4", "6-4", "7-4"}

PVE_ROUND: set[str] = {"1-3", "1-4", "2-7", "3-7", "4-7", "5-7", "6-7", "7-7"}

PVP_ROUND: set[str] = {"2-1", "2-2", "2-3", "2-5", "2-6",
                       "3-1", "3-2", "3-3", "3-5", "3-6",
                       "4-1", "4-2", "4-3", "4-5", "4-6",
                       "5-1", "5-2", "5-3", "5-5", "5-6",
                       "6-1", "6-2", "6-3", "6-5", "6-6",
                       "7-1", "7-2", "7-3", "7-5", "7-6"}

PICKUP_ROUNDS: set[str] = {"2-1", "3-1", "4-1", "5-1", "6-1", "7-1"}

ANVIL_ROUNDS: set[str] = {"2-1", "2-5", "3-1", "3-5", "4-1", "4-5", "5-1", "5-5", "6-1", "6-5", "7-1", "7-5"}

AUGMENT_ROUNDS: set[str] = {"2-1", "3-2", "4-2"}

ITEM_PLACEMENT_ROUNDS: set[str] = {"2-2", "3-2", "4-2", "5-2",
                                   "6-2", "7-2", "2-5", "3-5", "4-5", "5-5", "6-5", "7-5"}

FINAL_COMP_ROUND = "4-5"

FULL_ITEMS = {"AdaptiveHelm": ("TearoftheGoddess", "NegatronCloak"),
                "ArchangelsStaff": ("TearoftheGoddess", "NeedlesslyLargeRod"),
                "Bloodthirster": ("BFSword", "NegatronCloak"),
                "BlueBuff": ("TearoftheGoddess", "TearoftheGoddess"),
                "BrambleVest": ("ChainVest", "ChainVest"),
                "Crownguard": ("NeedlesslyLargeRod", "ChainVest"),
                "Deathblade": ("BFSword", "BFSword"),
                "DragonsClaw": ("NegatronCloak", "NegatronCloak"),
                "EdgeofNight": ("BFSword", "ChainVest"),
                "EldritchEmblem": ("Spatula", "GiantsBelt"),
                "Evenshroud": ("NegatronCloak", "GiantsBelt"),
                "FaerieEmblem": ("Spatula", "TearoftheGoddess"),
                "FrostEmblem": ("Spatula", "ChainVest"),
                "GargoyleStoneplate": ("ChainVest", "NegatronCloak"),
                "GiantSlayer": ("BFSword", "RecurveBow"),
                "Guardbreaker": ("GiantsBelt", "SparringGloves"),
                "GuinsoosRageblade": ("NeedlesslyLargeRod", "RecurveBow"),
                "HandofJustice": ("SparringGloves", "TearoftheGoddess"),
                "HextechGunblade": ("BFSword", "NeedlesslyLargeRod"),
                "HoneymancyEmblem": ("Spatula", "SparringGloves"),
                "InfinityEdge": ("BFSword", "SparringGloves"),
                "IonicSpark": ("NeedlesslyLargeRod", "NegatronCloak"),
                "JeweledGauntlet": ("SparringGloves", "NeedlesslyLargeRod"),
                "LastWhisper": ("RecurveBow", "SparringGloves"),
                "Morellonomicon": ("NeedlesslyLargeRod", "GiantsBelt"),
                "NashorsTooth": ("RecurveBow", "GiantsBelt"),
                "PortalEmblem": ("Spatula", "NeedlesslyLargeRod"),
                "ProtectorsVow": ("ChainVest", "TearoftheGoddess"),
                "PyroEmblem": ("Spatula", "RecurveBow"),
                "Quicksilver": ("NegatronCloak", "SparringGloves"),
                "RabadonsDeathcap": ("NeedlesslyLargeRod", "NeedlesslyLargeRod"),
                "RedBuff": ("RecurveBow", "RecurveBow"),
                "Redemption": ("TearoftheGoddess", "GiantsBelt"),
                "RunaansHurricane": ("RecurveBow", "NegatronCloak"),
                "SpearofShojin": ("BFSword", "TearoftheGoddess"),
                "StatikkShiv": ("TearoftheGoddess", "RecurveBow"),
                "SteadfastHeart": ("SparringGloves", "ChainVest"),
                "SteraksGage": ("BFSword", "GiantsBelt"),
                "SugarcraftEmblem": ("Spatula", "BFSword"),
                "SunfireCape": ("ChainVest", "GiantsBelt"),
                "TacticiansCrown": ("Spatula", "Spatula"),
                "ThiefsGloves": ("SparringGloves", "SparringGloves"),
                "TitansResolve": ("ChainVest", "RecurveBow"),
                "WarmogsArmor": ("GiantsBelt", "GiantsBelt"),
                "WitchcraftEmblem": ("Spatula", "NegatronCloak")
            }

def champion_board_size(champion: str) -> int:
    """Takes a string (champion name) and returns board size of champion"""
    return CHAMPIONS[champion]["Board Size"]


def champion_gold_cost(champion: str) -> int:
    """Takes a string (champion name) and returns gold of champion"""
    return CHAMPIONS[champion]["Gold"]
