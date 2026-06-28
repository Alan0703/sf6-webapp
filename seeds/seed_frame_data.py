from app.extensions import db
from app.models.character import Character, Move, FrameData

# ===== 隆 (Ryu) 招式與幀數 =====
RYU_MOVES = [
    # 普通技
    {'name': 'Standing Light Punch',  'name_zh': '站立弱拳',  'input_notation': 'LP',    'move_type': 'normal',
     'frame': {'startup_frames': 4,  'active_frames': 3, 'recovery_frames': 8,  'hit_advantage': 4,   'block_advantage': 2,  'damage': 300,  'stun': 200, 'cancel_options': 'special,super'}},
    {'name': 'Standing Medium Punch', 'name_zh': '站立中拳',  'input_notation': 'MP',    'move_type': 'normal',
     'frame': {'startup_frames': 6,  'active_frames': 4, 'recovery_frames': 11, 'hit_advantage': 2,   'block_advantage': 0,  'damage': 700,  'stun': 400, 'cancel_options': 'special,super'}},
    {'name': 'Standing Heavy Punch',  'name_zh': '站立強拳',  'input_notation': 'HP',    'move_type': 'normal',
     'frame': {'startup_frames': 8,  'active_frames': 5, 'recovery_frames': 20, 'hit_advantage': 2,   'block_advantage': -2, 'damage': 1000, 'stun': 600, 'cancel_options': 'super'}},
    {'name': 'Standing Light Kick',   'name_zh': '站立弱踢',  'input_notation': 'LK',    'move_type': 'normal',
     'frame': {'startup_frames': 5,  'active_frames': 3, 'recovery_frames': 9,  'hit_advantage': 3,   'block_advantage': 1,  'damage': 300,  'stun': 200, 'cancel_options': 'special,super'}},
    {'name': 'Standing Medium Kick',  'name_zh': '站立中踢',  'input_notation': 'MK',    'move_type': 'normal',
     'frame': {'startup_frames': 7,  'active_frames': 5, 'recovery_frames': 14, 'hit_advantage': 0,   'block_advantage': -2, 'damage': 800,  'stun': 400, 'cancel_options': 'special,super'}},
    {'name': 'Standing Heavy Kick',   'name_zh': '站立強踢',  'input_notation': 'HK',    'move_type': 'normal',
     'frame': {'startup_frames': 9,  'active_frames': 5, 'recovery_frames': 22, 'hit_advantage': 4,   'block_advantage': -1, 'damage': 1100, 'stun': 600, 'cancel_options': 'super'}},
    {'name': 'Crouching Light Punch', 'name_zh': '蹲下弱拳',  'input_notation': '2LP',   'move_type': 'normal',
     'frame': {'startup_frames': 4,  'active_frames': 2, 'recovery_frames': 8,  'hit_advantage': 5,   'block_advantage': 3,  'damage': 200,  'stun': 200, 'cancel_options': 'special,super'}},
    {'name': 'Crouching Medium Punch','name_zh': '蹲下中拳',  'input_notation': '2MP',   'move_type': 'normal',
     'frame': {'startup_frames': 7,  'active_frames': 4, 'recovery_frames': 12, 'hit_advantage': 2,   'block_advantage': -1, 'damage': 700,  'stun': 400, 'cancel_options': 'special,super'}},
    {'name': 'Crouching Heavy Punch', 'name_zh': '蹲下強拳',  'input_notation': '2HP',   'move_type': 'normal',
     'frame': {'startup_frames': 9,  'active_frames': 3, 'recovery_frames': 18, 'hit_advantage': 3,   'block_advantage': -3, 'damage': 1000, 'stun': 600, 'cancel_options': 'special,super'}},
    {'name': 'Crouching Light Kick',  'name_zh': '蹲下弱踢',  'input_notation': '2LK',   'move_type': 'normal',
     'frame': {'startup_frames': 5,  'active_frames': 2, 'recovery_frames': 9,  'hit_advantage': 4,   'block_advantage': 2,  'damage': 200,  'stun': 200, 'cancel_options': 'special,super'}},
    {'name': 'Crouching Medium Kick', 'name_zh': '蹲下中踢',  'input_notation': '2MK',   'move_type': 'normal',
     'frame': {'startup_frames': 7,  'active_frames': 5, 'recovery_frames': 14, 'hit_advantage': -1,  'block_advantage': -3, 'damage': 800,  'stun': 400, 'cancel_options': 'special,super'}},
    {'name': 'Crouching Heavy Kick',  'name_zh': '蹲下強踢',  'input_notation': '2HK',   'move_type': 'normal',
     'frame': {'startup_frames': 9,  'active_frames': 3, 'recovery_frames': 22, 'hit_advantage': -4,  'block_advantage': -8, 'damage': 1100, 'stun': 600, 'cancel_options': None}},
    # 指令普通技
    {'name': 'Solar Plexus Strike',   'name_zh': '太陽神經叢打擊', 'input_notation': '6MP', 'move_type': 'command_normal',
     'frame': {'startup_frames': 14, 'active_frames': 5, 'recovery_frames': 18, 'hit_advantage': 2,   'block_advantage': -2, 'damage': 800,  'stun': 500, 'cancel_options': 'special,super'}},
    # 必殺技
    {'name': 'Hadoken',          'name_zh': '波動拳',    'input_notation': '236P',   'move_type': 'special',
     'frame': {'startup_frames': 13, 'active_frames': None, 'recovery_frames': 37, 'hit_advantage': None, 'block_advantage': -1, 'damage': 1200, 'chip_damage': 120, 'stun': 500, 'cancel_options': 'super', 'is_projectile': True}},
    {'name': 'Shoryuken',        'name_zh': '昇龍拳',    'input_notation': '623P',   'move_type': 'special',
     'frame': {'startup_frames': 3,  'active_frames': 2, 'recovery_frames': 39, 'hit_advantage': None, 'block_advantage': -30,'damage': 1500, 'stun': 600, 'cancel_options': 'super'}},
    {'name': 'Tatsumaki Senpukyaku', 'name_zh': '龍捲旋風腳', 'input_notation': '214K', 'move_type': 'special',
     'frame': {'startup_frames': 7,  'active_frames': 3, 'recovery_frames': 25, 'hit_advantage': None, 'block_advantage': -8, 'damage': 1100, 'stun': 500, 'cancel_options': 'super'}},
    {'name': 'Hashogeki',        'name_zh': '波掌撃',    'input_notation': '236P (charge)', 'move_type': 'special',
     'frame': {'startup_frames': 16, 'active_frames': 5, 'recovery_frames': 20, 'hit_advantage': 2,   'block_advantage': -2, 'damage': 900,  'stun': 400, 'cancel_options': 'super'}},
    # 超必殺技
    {'name': 'Shin Hashogeki',   'name_zh': '真・波掌撃', 'input_notation': '236236P',  'move_type': 'super_art', 'super_level': 1,
     'frame': {'startup_frames': 8, 'active_frames': None, 'recovery_frames': 50, 'hit_advantage': None, 'block_advantage': -22, 'damage': 2500, 'stun': 0, 'cancel_options': None, 'is_projectile': True}},
    {'name': 'Shin Shoryuken',   'name_zh': '真・昇龍拳', 'input_notation': '236236P',  'move_type': 'super_art', 'super_level': 2,
     'frame': {'startup_frames': 5, 'active_frames': 2,    'recovery_frames': 45, 'hit_advantage': None, 'block_advantage': -38, 'damage': 3500, 'stun': 0, 'cancel_options': None}},
    {'name': 'Shinkuu Hadoken',  'name_zh': '真空波動拳', 'input_notation': '236236P',  'move_type': 'super_art', 'super_level': 3,
     'frame': {'startup_frames': 9, 'active_frames': None, 'recovery_frames': 60, 'hit_advantage': None, 'block_advantage': -25, 'damage': 4500, 'stun': 0, 'cancel_options': None, 'is_projectile': True}},
]

# ===== 肯 (Ken) 招式與幀數 =====
KEN_MOVES = [
    {'name': 'Standing Light Punch',  'name_zh': '站立弱拳',  'input_notation': 'LP',    'move_type': 'normal',
     'frame': {'startup_frames': 4,  'active_frames': 3, 'recovery_frames': 8,  'hit_advantage': 4,   'block_advantage': 2,  'damage': 300,  'stun': 200, 'cancel_options': 'special,super'}},
    {'name': 'Standing Medium Punch', 'name_zh': '站立中拳',  'input_notation': 'MP',    'move_type': 'normal',
     'frame': {'startup_frames': 5,  'active_frames': 4, 'recovery_frames': 11, 'hit_advantage': 3,   'block_advantage': 1,  'damage': 700,  'stun': 400, 'cancel_options': 'special,super'}},
    {'name': 'Standing Heavy Punch',  'name_zh': '站立強拳',  'input_notation': 'HP',    'move_type': 'normal',
     'frame': {'startup_frames': 8,  'active_frames': 5, 'recovery_frames': 19, 'hit_advantage': 3,   'block_advantage': -1, 'damage': 1000, 'stun': 600, 'cancel_options': 'super'}},
    {'name': 'Crouching Light Punch', 'name_zh': '蹲下弱拳',  'input_notation': '2LP',   'move_type': 'normal',
     'frame': {'startup_frames': 4,  'active_frames': 2, 'recovery_frames': 8,  'hit_advantage': 5,   'block_advantage': 3,  'damage': 200,  'stun': 200, 'cancel_options': 'special,super'}},
    {'name': 'Crouching Medium Kick', 'name_zh': '蹲下中踢',  'input_notation': '2MK',   'move_type': 'normal',
     'frame': {'startup_frames': 6,  'active_frames': 4, 'recovery_frames': 13, 'hit_advantage': 0,   'block_advantage': -2, 'damage': 700,  'stun': 400, 'cancel_options': 'special,super'}},
    {'name': 'Crouching Heavy Kick',  'name_zh': '蹲下強踢',  'input_notation': '2HK',   'move_type': 'normal',
     'frame': {'startup_frames': 8,  'active_frames': 4, 'recovery_frames': 20, 'hit_advantage': -3,  'block_advantage': -7, 'damage': 1000, 'stun': 600, 'cancel_options': None}},
    {'name': 'Hadoken',           'name_zh': '波動拳',    'input_notation': '236P',   'move_type': 'special',
     'frame': {'startup_frames': 13, 'active_frames': None, 'recovery_frames': 35, 'hit_advantage': None, 'block_advantage': -1, 'damage': 1100, 'chip_damage': 110, 'stun': 400, 'cancel_options': 'super', 'is_projectile': True}},
    {'name': 'Shoryuken',         'name_zh': '昇龍拳',    'input_notation': '623P',   'move_type': 'special',
     'frame': {'startup_frames': 3,  'active_frames': 2, 'recovery_frames': 37, 'hit_advantage': None, 'block_advantage': -28,'damage': 1400, 'stun': 600, 'cancel_options': 'super'}},
    {'name': 'Tatsumaki Senpukyaku', 'name_zh': '龍捲旋風腳', 'input_notation': '214K', 'move_type': 'special',
     'frame': {'startup_frames': 6,  'active_frames': 4, 'recovery_frames': 23, 'hit_advantage': None, 'block_advantage': -6, 'damage': 1200, 'stun': 500, 'cancel_options': 'super'}},
    {'name': 'Dragonlash Kick',   'name_zh': '飛燕昇龍腳', 'input_notation': '236K',  'move_type': 'special',
     'frame': {'startup_frames': 12, 'active_frames': 4, 'recovery_frames': 22, 'hit_advantage': 2,   'block_advantage': -3, 'damage': 1000, 'stun': 400, 'cancel_options': 'super'}},
    {'name': 'Jinrai Kick',       'name_zh': '迅雷蹴',    'input_notation': '214K',  'move_type': 'special',
     'frame': {'startup_frames': 18, 'active_frames': 4, 'recovery_frames': 18, 'hit_advantage': 4,   'block_advantage': 0,  'damage': 900,  'stun': 400, 'cancel_options': 'super'}},
    {'name': 'Shippu Jinraikyaku','name_zh': '疾風迅雷脚', 'input_notation': '214214K','move_type': 'super_art', 'super_level': 1,
     'frame': {'startup_frames': 5, 'active_frames': 3, 'recovery_frames': 40, 'hit_advantage': None, 'block_advantage': -24, 'damage': 2800, 'stun': 0, 'cancel_options': None}},
    {'name': 'Shinryuken',        'name_zh': '神龍拳',    'input_notation': '623623P','move_type': 'super_art', 'super_level': 2,
     'frame': {'startup_frames': 4, 'active_frames': 3, 'recovery_frames': 50, 'hit_advantage': None, 'block_advantage': -36, 'damage': 3200, 'stun': 0, 'cancel_options': None}},
    {'name': 'Guren Eshoken',     'name_zh': '紅蓮圓掌功', 'input_notation': '236236P','move_type': 'super_art', 'super_level': 3,
     'frame': {'startup_frames': 7, 'active_frames': None, 'recovery_frames': 55, 'hit_advantage': None, 'block_advantage': -30, 'damage': 4200, 'stun': 0, 'cancel_options': None}},
]

# ===== 路克 (Luke) 招式與幀數 =====
LUKE_MOVES = [
    {'name': 'Standing Light Punch',  'name_zh': '站立弱拳',  'input_notation': 'LP',    'move_type': 'normal',
     'frame': {'startup_frames': 5,  'active_frames': 3, 'recovery_frames': 8,  'hit_advantage': 4,   'block_advantage': 2,  'damage': 300,  'stun': 200, 'cancel_options': 'special,super'}},
    {'name': 'Standing Medium Punch', 'name_zh': '站立中拳',  'input_notation': 'MP',    'move_type': 'normal',
     'frame': {'startup_frames': 6,  'active_frames': 5, 'recovery_frames': 11, 'hit_advantage': 2,   'block_advantage': 0,  'damage': 700,  'stun': 400, 'cancel_options': 'special,super'}},
    {'name': 'Standing Heavy Punch',  'name_zh': '站立強拳',  'input_notation': 'HP',    'move_type': 'normal',
     'frame': {'startup_frames': 9,  'active_frames': 5, 'recovery_frames': 22, 'hit_advantage': 1,   'block_advantage': -3, 'damage': 1000, 'stun': 600, 'cancel_options': 'super'}},
    {'name': 'Standing Light Kick',   'name_zh': '站立弱踢',  'input_notation': 'LK',    'move_type': 'normal',
     'frame': {'startup_frames': 5,  'active_frames': 3, 'recovery_frames': 9,  'hit_advantage': 3,   'block_advantage': 1,  'damage': 300,  'stun': 200, 'cancel_options': 'special,super'}},
    {'name': 'Standing Heavy Kick',   'name_zh': '站立強踢',  'input_notation': 'HK',    'move_type': 'normal',
     'frame': {'startup_frames': 10, 'active_frames': 4, 'recovery_frames': 21, 'hit_advantage': 3,   'block_advantage': -1, 'damage': 1100, 'stun': 600, 'cancel_options': 'super'}},
    {'name': 'Crouching Light Punch', 'name_zh': '蹲下弱拳',  'input_notation': '2LP',   'move_type': 'normal',
     'frame': {'startup_frames': 4,  'active_frames': 3, 'recovery_frames': 8,  'hit_advantage': 5,   'block_advantage': 3,  'damage': 200,  'stun': 200, 'cancel_options': 'special,super'}},
    {'name': 'Crouching Medium Punch','name_zh': '蹲下中拳',  'input_notation': '2MP',   'move_type': 'normal',
     'frame': {'startup_frames': 7,  'active_frames': 3, 'recovery_frames': 14, 'hit_advantage': 1,   'block_advantage': -2, 'damage': 700,  'stun': 400, 'cancel_options': 'special,super'}},
    {'name': 'Crouching Heavy Kick',  'name_zh': '蹲下強踢',  'input_notation': '2HK',   'move_type': 'normal',
     'frame': {'startup_frames': 10, 'active_frames': 3, 'recovery_frames': 23, 'hit_advantage': -4,  'block_advantage': -8, 'damage': 1100, 'stun': 600, 'cancel_options': None}},
    {'name': 'Flash Knuckle',     'name_zh': '強光鉤拳',  'input_notation': '41236P', 'move_type': 'special',
     'frame': {'startup_frames': 17, 'active_frames': 5, 'recovery_frames': 22, 'hit_advantage': 2,   'block_advantage': -3, 'damage': 1000, 'stun': 500, 'cancel_options': 'super'}},
    {'name': 'Sand Blast',        'name_zh': '沙塵爆',    'input_notation': '236P',   'move_type': 'special',
     'frame': {'startup_frames': 14, 'active_frames': None, 'recovery_frames': 30, 'hit_advantage': None, 'block_advantage': -2, 'damage': 1100, 'chip_damage': 110, 'stun': 400, 'cancel_options': 'super', 'is_projectile': True}},
    {'name': 'Avenger',           'name_zh': '復仇者',    'input_notation': '214K',   'move_type': 'special',
     'frame': {'startup_frames': 18, 'active_frames': 4, 'recovery_frames': 25, 'hit_advantage': 0,   'block_advantage': -4, 'damage': 900,  'stun': 400, 'cancel_options': 'super'}},
    {'name': 'Luke Slam Bang',    'name_zh': '路克猛擊',  'input_notation': '236236P', 'move_type': 'super_art', 'super_level': 1,
     'frame': {'startup_frames': 7, 'active_frames': 4, 'recovery_frames': 42, 'hit_advantage': None, 'block_advantage': -28, 'damage': 2600, 'stun': 0, 'cancel_options': None}},
    {'name': 'Super Flash Knuckle','name_zh': '超光鉤拳',  'input_notation': '41236P (SA2)', 'move_type': 'super_art', 'super_level': 2,
     'frame': {'startup_frames': 5, 'active_frames': 6, 'recovery_frames': 38, 'hit_advantage': None, 'block_advantage': -32, 'damage': 3300, 'stun': 0, 'cancel_options': None}},
    {'name': 'Maximum Pressure',  'name_zh': '最大壓力',  'input_notation': '236236P (SA3)', 'move_type': 'super_art', 'super_level': 3,
     'frame': {'startup_frames': 6, 'active_frames': None, 'recovery_frames': 52, 'hit_advantage': None, 'block_advantage': -26, 'damage': 4300, 'stun': 0, 'cancel_options': None}},
]

CHARACTER_MOVES = {
    'Ryu':  RYU_MOVES,
    'Ken':  KEN_MOVES,
    'Luke': LUKE_MOVES,
}


def seed_frame_data():
    for char_name, moves_data in CHARACTER_MOVES.items():
        char = Character.query.filter_by(name=char_name).first()
        if not char:
            continue

        for move_data in moves_data:
            frame_data = move_data.pop('frame', {})
            exists = Move.query.filter_by(
                character_id=char.id,
                name=move_data['name']
            ).first()

            if not exists:
                move = Move(character_id=char.id, **move_data)
                db.session.add(move)
                db.session.flush()

                fd = FrameData(move_id=move.id, **frame_data)
                db.session.add(fd)
            else:
                # 還原 frame_data 供下次使用（冪等性）
                move_data['frame'] = frame_data

    db.session.commit()
