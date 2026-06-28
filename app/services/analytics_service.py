"""數據分析運算（依規格書 5 表）。

僅使用既有資料表：Account / Character / UsingCharacter / Skill / Form。
"""
from sqlalchemy import func
from app.extensions import db
from app.models import Account, Character, UsingCharacter, Skill, Form


# ─── 角色面 ───────────────────────────────────────────
def character_popularity():
    """各角色被收藏次數、平均分、最高分（依收藏數排序）。"""
    rows = db.session.query(
        Character.name,
        func.count(UsingCharacter.uid).label('cnt'),
        func.avg(UsingCharacter.score).label('avg_score'),
        func.max(UsingCharacter.score).label('max_score'),
    ).outerjoin(UsingCharacter, Character.cid == UsingCharacter.cid)\
     .group_by(Character.cid)\
     .order_by(func.count(UsingCharacter.uid).desc(), Character.name).all()

    return [{
        'name': r.name,
        'count': r.cnt,
        'avg_score': round(r.avg_score, 1) if r.avg_score is not None else 0,
        'max_score': r.max_score or 0,
    } for r in rows]


# ─── 招式面 ───────────────────────────────────────────
def skill_type_distribution():
    """招式類型 A/B/C 各有幾招。"""
    rows = db.session.query(Skill.type, func.count(Skill.sid))\
        .group_by(Skill.type).all()
    dist = {'A': 0, 'B': 0, 'C': 0}
    for t, c in rows:
        dist[t] = c
    return dist


def character_power():
    """各角色技能的總攻擊力、平均攻擊力、招式數（依總攻擊力排序）。"""
    rows = db.session.query(
        Character.name,
        func.coalesce(func.sum(Skill.atk), 0).label('total_atk'),
        func.coalesce(func.avg(Skill.atk), 0).label('avg_atk'),
        func.count(Skill.sid).label('skill_cnt'),
    ).outerjoin(Skill, Character.cid == Skill.cid)\
     .group_by(Character.cid)\
     .order_by(func.coalesce(func.sum(Skill.atk), 0).desc()).all()

    return [{
        'name': r.name,
        'total_atk': int(r.total_atk),
        'avg_atk': round(r.avg_atk, 1),
        'skill_cnt': r.skill_cnt,
    } for r in rows]


def top_skills(limit=10):
    """攻擊力最高的招式排行。"""
    rows = db.session.query(Skill.name, Character.name.label('char_name'),
                            Skill.atk, Skill.type)\
        .join(Character, Skill.cid == Character.cid)\
        .order_by(Skill.atk.desc()).limit(limit).all()
    return [{'name': r.name, 'char_name': r.char_name,
             'atk': r.atk, 'type': r.type} for r in rows]


# ─── 使用者面 ─────────────────────────────────────────
def player_leaderboard(limit=10):
    """使用者總分 / 平均分 / 收藏角色數排行（依總分）。"""
    rows = db.session.query(
        Account.name,
        func.coalesce(func.sum(UsingCharacter.score), 0).label('total'),
        func.coalesce(func.avg(UsingCharacter.score), 0).label('avg'),
        func.count(UsingCharacter.cid).label('cnt'),
    ).outerjoin(UsingCharacter, Account.uid == UsingCharacter.uid)\
     .group_by(Account.uid)\
     .order_by(func.coalesce(func.sum(UsingCharacter.score), 0).desc()).limit(limit).all()

    return [{
        'name': r.name,
        'total': int(r.total),
        'avg': round(r.avg, 1),
        'count': r.cnt,
    } for r in rows]


# ─── 分數分布 ─────────────────────────────────────────
def score_distribution():
    """分數區間直方圖（每 500 一段）。"""
    buckets = [(0, 499), (500, 999), (1000, 1499), (1500, 1999), (2000, None)]
    labels, counts = [], []
    for lo, hi in buckets:
        q = UsingCharacter.query.filter(UsingCharacter.score >= lo)
        if hi is not None:
            q = q.filter(UsingCharacter.score <= hi)
            labels.append(f'{lo}-{hi}')
        else:
            labels.append(f'{lo}+')
        counts.append(q.count())
    return {'labels': labels, 'counts': counts}


# ─── 總覽 ─────────────────────────────────────────────
def summary():
    cnt, avg, mx, mn = db.session.query(
        func.count(UsingCharacter.uid),
        func.avg(UsingCharacter.score),
        func.max(UsingCharacter.score),
        func.min(UsingCharacter.score),
    ).first()
    return {
        'accounts': Account.query.count(),
        'characters': Character.query.count(),
        'skills': Skill.query.count(),
        'collections': cnt or 0,
        'forms': Form.query.count(),
        'avg_score': round(avg, 1) if avg is not None else 0,
        'max_score': mx or 0,
        'min_score': mn or 0,
    }


def support_stats():
    """客服統計：表單總數、提出表單的使用者數、各使用者表單數。"""
    total = Form.query.count()
    distinct_users = db.session.query(func.count(func.distinct(Form.uid)))\
        .filter(Form.uid.isnot(None)).scalar() or 0
    per_user = db.session.query(Account.name, func.count(Form.fid).label('cnt'))\
        .join(Form, Account.uid == Form.uid)\
        .group_by(Account.uid)\
        .order_by(func.count(Form.fid).desc()).all()
    return {
        'total': total,
        'distinct_users': distinct_users,
        'per_user': [{'name': n, 'count': c} for n, c in per_user],
    }
