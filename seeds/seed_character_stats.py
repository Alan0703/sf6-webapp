from datetime import date
from sqlalchemy import func
from app.extensions import db
from app.models.character import Character
from app.models.player import PlayerProfile
from app.models.analytics import CharacterStat


def seed_character_stats():
    today = date.today()
    characters = Character.query.all()

    stats = []
    for char in characters:
        profiles = PlayerProfile.query.filter_by(character_id=char.id).all()
        if not profiles:
            continue

        pick_count = len(profiles)
        win_count = sum(p.wins for p in profiles)
        loss_count = sum(p.losses for p in profiles)
        lp_values = [p.lp for p in profiles]
        avg_lp = round(sum(lp_values) / len(lp_values), 1) if lp_values else 0
        top_lp = max(lp_values) if lp_values else 0

        stats.append({'char': char, 'pick_count': pick_count, 'avg_lp': avg_lp, 'top_lp': top_lp,
                      'win_count': win_count, 'loss_count': loss_count})

    # 依使用率排序，指定 usage_rank
    stats.sort(key=lambda x: x['pick_count'], reverse=True)

    for rank, s in enumerate(stats, start=1):
        exists = CharacterStat.query.filter_by(
            character_id=s['char'].id,
            stat_date=today
        ).first()
        if not exists:
            cs = CharacterStat(
                character_id=s['char'].id,
                stat_date=today,
                pick_count=s['pick_count'],
                win_count=s['win_count'],
                loss_count=s['loss_count'],
                avg_lp=s['avg_lp'],
                top_lp=s['top_lp'],
                usage_rank=rank,
            )
            db.session.add(cs)

    db.session.commit()
