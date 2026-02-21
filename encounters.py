# encounters.py
from flask import Blueprint, render_template, session

bp = Blueprint("encounter", __name__, url_prefix="/inn")

# ---------------------------------------------------------------------------
# Adventure hook data
# ---------------------------------------------------------------------------

BULLETIN_BOARD_QUESTS = [
    {
        "id": "missing_merchant",
        "title": "MISSING: Merchant Aldric Voss",
        "posted_by": "Constable Maren Duskwall",
        "description": (
            "Aldric Voss, a well-known traveling merchant, was last seen "
            "heading north along the Old Mill Road three days ago. His cart "
            "was found overturned near the Thornwood crossing, but there was "
            "no sign of Aldric or his goods. A reward of 50 gold pieces is "
            "offered for information leading to his safe return."
        ),
        "reward": "50 gp",
        "difficulty": "Easy",
        "hook_type": "Rescue",
    },
    {
        "id": "rat_cellar",
        "title": "HELP WANTED: Pest Problem at the Grinning Goat",
        "posted_by": "Berta Hearthstone, Innkeeper",
        "description": (
            "Something has taken up residence in the cellar beneath the "
            "Grinning Goat tavern. At first it was just a few rats, but now "
            "the noises have gotten louder and stranger -- scratching, "
            "chittering, and what sounds like digging. Berta is offering free "
            "room and board for a week plus 15 gold to anyone brave enough "
            "to clear the cellar out. She warns that the last person who "
            "went down there came back up pale and shaking, refusing to talk "
            "about what they saw."
        ),
        "reward": "15 gp + free room and board for one week",
        "difficulty": "Easy",
        "hook_type": "Dungeon Crawl",
    },
    {
        "id": "goblin_raids",
        "title": "URGENT: Goblin Raids on Farmsteads",
        "posted_by": "Mayor Theron Ashwick",
        "description": (
            "For three weeks running, goblin raiding parties have struck "
            "the outlying farms east of Willowmere. Livestock has been "
            "stolen, barns burned, and the Fenwick family was driven from "
            "their homestead entirely. The town militia is spread thin "
            "guarding the walls. The Mayor is calling on any able-bodied "
            "adventurers to track the goblins back to their lair and put an "
            "end to these raids. Payment of 75 gold upon proof of success."
        ),
        "reward": "75 gp",
        "difficulty": "Medium",
        "hook_type": "Combat / Exploration",
    },
    {
        "id": "haunted_ruins",
        "title": "NOTICE: Strange Lights at Greymoor Keep",
        "posted_by": "Brother Caelum, Temple of the Dawnfather",
        "description": (
            "Travelers along the western road have reported eerie lights "
            "flickering in the windows of Greymoor Keep, a ruin that has "
            "stood abandoned for over a century. Brother Caelum suspects "
            "that someone -- or something -- has disturbed the rest of those "
            "interred in the keep's crypts. He seeks volunteers to "
            "investigate and, if necessary, consecrate the grounds. The "
            "temple will provide healing supplies and a modest stipend."
        ),
        "reward": "30 gp + healing potions",
        "difficulty": "Medium",
        "hook_type": "Investigation / Undead",
    },
]

TAVERN_RUMORS = [
    {
        "id": "smuggler_ring",
        "speaker": "A grizzled dockworker nursing a half-empty tankard",
        "setting": (
            "You settle onto a stool at the bar of the Grinning Goat. The "
            "tavern is warm and loud, thick with pipe smoke and the smell of "
            "stew. To your left, a grizzled dockworker stares into his drink, "
            "muttering to no one in particular."
        ),
        "dialogue": (
            "\"You didn't hear this from me, friend, but there's a reason "
            "fish prices went up last month. It ain't the weather. There's "
            "folk using the old smuggler tunnels under the docks again -- "
            "moving crates in the dead of night. I seen the lantern signals "
            "from the warehouse on Pier Seven. Whatever they're bringing in, "
            "it ain't fish.\""
        ),
        "lead": (
            "The dockworker won't say more, but you notice him glance "
            "nervously at a hooded figure sitting alone in the far corner "
            "booth. Pier Seven and the old smuggler tunnels could be worth "
            "investigating after dark."
        ),
        "difficulty": "Medium",
        "hook_type": "Investigation / Stealth",
    },
    {
        "id": "cursed_well",
        "speaker": "A young farmhand with dirt-caked boots",
        "setting": (
            "The evening crowd at the Grinning Goat is thinner than usual. "
            "A young farmhand slumps into the seat across from you "
            "uninvited, looking like he hasn't slept in days."
        ),
        "dialogue": (
            "\"Nobody believes me, but I know what I saw. The well on the "
            "Aldridge property -- the one they boarded up years ago -- the "
            "boards are broken open. And the water down there? It glows. "
            "Green, like foxfire, but wrong somehow. My dog wouldn't go near "
            "it. Pulled against the lead and howled. And the next morning, "
            "the crops in the nearest field were all dead. Withered "
            "overnight, black as charcoal.\""
        ),
        "lead": (
            "The farmhand draws a rough map on a napkin showing how to reach "
            "the Aldridge property. He begs you to look into it before "
            "whatever is down there spreads further."
        ),
        "difficulty": "Medium",
        "hook_type": "Mystery / Exploration",
    },
    {
        "id": "bounty_hunter",
        "speaker": "A scarred half-elf bounty hunter buying rounds for the house",
        "setting": (
            "The mood in the tavern lifts when a scarred half-elf in a "
            "weathered leather coat pushes through the door and slaps a "
            "pouch of coins on the bar, calling for a round on her. As "
            "the drinks flow, she catches your eye and waves you over."
        ),
        "dialogue": (
            "\"Name's Sera Blackthorn. I've been tracking a bandit captain "
            "called Reddick the Crow for two months now. His gang hit a "
            "caravan carrying temple relics and I mean to get them back. "
            "Tracked him to somewhere in the Briarwood, but that forest is "
            "no place to go alone. I could use someone who can handle "
            "themselves. The temple's offering 100 gold for the relics, and "
            "there's a provincial bounty of 50 on Reddick's head. I'll "
            "split it fair.\""
        ),
        "lead": (
            "Sera unfolds a hand-drawn map of the Briarwood, marking the "
            "last known location of Reddick's camp. She plans to head out "
            "at dawn and offers to meet you at the town gate."
        ),
        "difficulty": "Hard",
        "hook_type": "Combat / Tracking",
    },
]

TOWNSHIP_ENCOUNTERS = [
    {
        "id": "herbalist_plea",
        "npc_name": "Old Miriel",
        "npc_description": "a wiry woman with silver-streaked hair and herb-stained hands",
        "setting": (
            "Walking along the cobbled lane toward the market square, you "
            "nearly collide with a wiry woman hurrying out of a narrow "
            "apothecary shop. Dried herbs spill from a basket clutched to "
            "her chest and scatter across the stones."
        ),
        "dialogue": (
            "\"Oh, bless you -- I'm sorry, I'm sorry, I'm all in a state. "
            "It's my granddaughter, you see. She's come down with a fever "
            "unlike anything I've treated in forty years of herbcraft. I "
            "need moonpetal blossoms -- they only grow in the Silverfen "
            "Marsh -- but these old legs can't make that journey anymore. "
            "The marsh has gotten dangerous besides; folk say will-o'-wisps "
            "have been seen there at night. Please, if you're the "
            "adventuring sort, could you fetch them for me? I can pay a "
            "little, and I'll brew you potions that will serve you well on "
            "the road.\""
        ),
        "lead": (
            "Miriel gives you a worn leather pouch to carry the moonpetals "
            "and sketches directions to the Silverfen Marsh, warning you to "
            "stay on the raised paths and never follow the lights."
        ),
        "reward": "25 gp + 3 healing potions",
        "difficulty": "Easy",
        "hook_type": "Fetch Quest / Exploration",
    },
    {
        "id": "guard_recruit",
        "npc_name": "Captain Edric Stonewall",
        "npc_description": "a broad-shouldered town guard with a worried look on his face",
        "setting": (
            "As you cross the town square, a broad-shouldered guard in "
            "dented plate armor steps into your path. He sizes you up with "
            "a practiced eye, then removes his helm and wipes his brow."
        ),
        "dialogue": (
            "\"You look like you can handle yourself. I'm Captain Edric "
            "Stonewall, and I'll be straight with you -- we're in trouble. "
            "Three of my best scouts went into the Ashwood two days ago to "
            "investigate reports of an organized bandit camp. None of them "
            "have returned. I can't send more guards without leaving the "
            "town exposed, and the Mayor won't authorize hiring mercenaries. "
            "But if a capable traveler happened to wander into the Ashwood "
            "and happened to find my people... well, the town would be "
            "grateful. Officially and unofficially.\""
        ),
        "lead": (
            "The captain hands you a crude map of the Ashwood with the "
            "scouts' planned route marked in red ink. He mentions that his "
            "scouts carried signal flares -- if you see red sparks above "
            "the treeline, head toward them."
        ),
        "reward": "60 gp + town guard favor",
        "difficulty": "Medium",
        "hook_type": "Rescue / Combat",
    },
    {
        "id": "mysterious_child",
        "npc_name": "A barefoot child with unsettling pale eyes",
        "npc_description": "a small, barefoot child who seems to appear from nowhere",
        "setting": (
            "You're admiring the stonework of the old fountain in the town "
            "square when a small hand tugs at your sleeve. You turn to find "
            "a barefoot child staring up at you with pale, almost luminous "
            "eyes. None of the townsfolk nearby seem to notice the child."
        ),
        "dialogue": (
            "\"The lady in the lake is crying. She's been crying for a long "
            "time. The bad man took her silver crown and now she can't rest. "
            "The crown is in the tower -- the broken one past the old "
            "bridge. Will you bring it back to her? She says she'll open "
            "the door for you. The one that's been locked since before the "
            "town was built.\""
        ),
        "lead": (
            "Before you can ask any questions, the child darts into an "
            "alley and vanishes. When you ask nearby townsfolk about the "
            "broken tower past the old bridge, they exchange uneasy glances "
            "and mention the ruins of Thornspire, a place most locals avoid. "
            "The 'lady in the lake' matches old legends about a fey spirit "
            "bound to Lake Crystalmere."
        ),
        "reward": "Unknown (fey bargain)",
        "difficulty": "Hard",
        "hook_type": "Mystery / Fey",
    },
]


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------

@bp.route("/")
def inn_landing():
    """Main adventure hub - the town of Willowmere."""
    character_name = session.get("race", "Adventurer")
    char_class = session.get("class", "")
    return render_template(
        "inn.html",
        character_race=character_name,
        char_class=char_class,
    )


@bp.route("/bulletin-board")
def bulletin_board():
    """Community bulletin board at the town square."""
    return render_template(
        "bulletin_board.html",
        quests=BULLETIN_BOARD_QUESTS,
    )


@bp.route("/tavern")
def tavern_rumors():
    """Overheard rumors at the Grinning Goat tavern."""
    return render_template(
        "tavern_rumor.html",
        rumors=TAVERN_RUMORS,
    )


@bp.route("/township")
def township_encounter():
    """An encounter with a local while walking through town."""
    return render_template(
        "township_encounter.html",
        encounters=TOWNSHIP_ENCOUNTERS,
    )
