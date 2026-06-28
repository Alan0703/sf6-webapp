import random
from app.extensions import db
from app.models.character import Character
from app.models.player import PlayerProfile

TIERS = ['Bronze', 'Silver', 'Gold', 'Platinum', 'Diamond', 'Master', 'Grandmaster']
TIER_LP_RANGE = {
    'Bronze':      (0,     4999),
    'Silver':      (5000,  9999),
    'Gold':        (10000, 14999),
    'Platinum':    (15000, 19999),
    'Diamond':     (20000, 24999),
    'Master':      (25000, 34999),
    'Grandmaster': (35000, 99999),
}

SAMPLE_NAMES = [
    'RyuMaster', 'SF6Pro', 'DriveImpact', 'FrameData', 'PerfectParry',
    'ComboKing', 'ZenithFighter', 'DragonFist', 'SonicBoom', 'SpinKick',
    'NeutralGame', 'WakeupDP', 'MashSRK', 'FootsiesGod', 'SaltMine',
    'RushdownKing', 'TurtleMode', 'GrabSurprise', 'OD Moves', 'BurnoutPanic',
]

PLATFORMS = ['PS5', 'PC', 'Xbox']


def seed_players():
    characters = Character.query.all()
    if not characters:
        return

    count = 0
    for char in characters:
        # 每個角色產生 30-60 筆玩家資料
        n = random.randint(30, 60)
        for i in range(n):
            tier = random.choice(TIERS)
            lp_min, lp_max = TIER_LP_RANGE[tier]
            lp = random.randint(lp_min, lp_max)
            wins = random.randint(10, 500)
            losses = random.randint(5, 300)
            win_rate = round(wins / (wins + losses) * 100, 1) if (wins + losses) > 0 else 50.0

            player_name = f"{random.choice(SAMPLE_NAMES)}_{char.name[:3]}_{i}"

            exists = PlayerProfile.query.filter_by(
                player_name=player_name,
                character_id=char.id
            ).first()
            if not exists:
                profile = PlayerProfile(
                    character_id=char.id,
                    player_name=player_name,
                    lp=lp,
                    tier=tier,
                    wins=wins,
                    losses=losses,
                    win_rate=win_rate,
                    platform=random.choice(PLATFORMS),
                )
                db.session.add(profile)
                count += 1

    db.session.commit()
