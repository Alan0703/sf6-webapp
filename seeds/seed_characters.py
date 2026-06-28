from app.extensions import db
from app.models.character import Character

SF6_CHARACTERS = [
    {'name': 'Ryu',       'name_zh': '隆',       'origin': '日本',   'fighting_style': '答鬥無道',              'health': 10000, 'stun_threshold': 8500},
    {'name': 'Ken',       'name_zh': '肯',       'origin': '美國',   'fighting_style': '疾風迅雷拳',            'health': 10000, 'stun_threshold': 8500},
    {'name': 'Luke',      'name_zh': '路克',     'origin': '美國',   'fighting_style': '制限解除格鬥術',        'health': 10000, 'stun_threshold': 8500},
    {'name': 'Chun-Li',   'name_zh': '春麗',     'origin': '中國',   'fighting_style': '中国拳法',              'health': 9500,  'stun_threshold': 8000},
    {'name': 'Guile',     'name_zh': '飛鷹',     'origin': '美國',   'fighting_style': '空軍格鬥術',            'health': 10000, 'stun_threshold': 8500},
    {'name': 'Zangief',   'name_zh': '桑吉爾夫', 'origin': '俄羅斯', 'fighting_style': '職業摔角',              'health': 11000, 'stun_threshold': 9000},
    {'name': 'Dhalsim',   'name_zh': '達席姆',   'origin': '印度',   'fighting_style': '瑜伽功',                'health': 9000,  'stun_threshold': 7500},
    {'name': 'E. Honda',  'name_zh': '本田',     'origin': '日本',   'fighting_style': '大相撲',                'health': 10500, 'stun_threshold': 8500},
    {'name': 'Blanka',    'name_zh': '布蘭卡',   'origin': '巴西',   'fighting_style': '野性格鬥',              'health': 10000, 'stun_threshold': 8500},
    {'name': 'Cammy',     'name_zh': '卡蜜',     'origin': '英國',   'fighting_style': '特殊部隊格鬥術',        'health': 9500,  'stun_threshold': 8000},
    {'name': 'Dee Jay',   'name_zh': '迪傑',     'origin': '牙買加', 'fighting_style': '馬克斯搖滾',            'health': 10000, 'stun_threshold': 8500},
    {'name': 'Manon',     'name_zh': '瑪儂',     'origin': '法國',   'fighting_style': '柔道 & 芭蕾',          'health': 10000, 'stun_threshold': 8500},
    {'name': 'Marisa',    'name_zh': '瑪麗莎',   'origin': '義大利', 'fighting_style': '馬其頓格鬥術',          'health': 11000, 'stun_threshold': 9000},
    {'name': 'Lily',      'name_zh': '百合',     'origin': '美國',   'fighting_style': '圖騰戰士格鬥術',        'health': 9500,  'stun_threshold': 8000},
    {'name': 'Jamie',     'name_zh': '傑米',     'origin': '中國',   'fighting_style': '醉拳',                  'health': 10000, 'stun_threshold': 8500},
    {'name': 'Kimberly',  'name_zh': '金柏莉',   'origin': '美國',   'fighting_style': '忍術 & 忍者格鬥術',    'health': 9500,  'stun_threshold': 8000},
    {'name': 'Juri',      'name_zh': '茱莉',     'origin': '韓國',   'fighting_style': '太極跆拳道',            'health': 9500,  'stun_threshold': 8000},
    {'name': 'JP',        'name_zh': 'JP',       'origin': '不明',   'fighting_style': '精神感應操作格鬥術',    'health': 9500,  'stun_threshold': 8000},
    {'name': 'A.K.I.',    'name_zh': '秋以',     'origin': '中國',   'fighting_style': '蛇功毒術',              'health': 9500,  'stun_threshold': 8000},
    {'name': 'Rashid',    'name_zh': '拉希德',   'origin': '中東',   'fighting_style': '旋風格鬥術',            'health': 9500,  'stun_threshold': 8000},
]


def seed_characters():
    for data in SF6_CHARACTERS:
        exists = Character.query.filter_by(name=data['name']).first()
        if not exists:
            char = Character(**data)
            db.session.add(char)
    db.session.commit()
