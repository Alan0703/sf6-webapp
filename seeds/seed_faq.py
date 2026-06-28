from app.extensions import db
from app.models.support import FAQ

FAQ_DATA = [
    # 基本操作
    {'question': '什麼是幀數（Frame）？',
     'answer': '幀數是街頭霸王6中計算時間的基本單位。遊戲以每秒60幀運行，因此1幀≈0.0167秒。起手幀是招式從輸入到判定啟動所需的幀數；有效幀是攻擊判定存在的幀數；收招幀是動作結束後角色的硬直幀數。',
     'category': '基本知識', 'order_rank': 1},
    {'question': '命中優劣幀（On Hit Advantage）是什麼？',
     'answer': '命中優劣幀是指招式擊中對手後，你相對於對手的幀數差距。正值代表你先出招（有利）；負值代表對手先動（不利）。若命中後為+3，表示你比對手多3幀可以行動。',
     'category': '基本知識', 'order_rank': 2},
    {'question': '格擋優劣幀（On Block Advantage）是什麼？',
     'answer': '格擋優劣幀是招式被格擋後的幀數差距。正值為有利（+frames），負值為不利（-frames）。若格擋後為-10以下，通常可以被對手以快速招式反擊（稱為「懲罰」）。',
     'category': '基本知識', 'order_rank': 3},
    {'question': '什麼是取消（Cancel）？',
     'answer': '取消是指在普通技的有效幀或收招幀期間輸入必殺技或超必殺技指令，使角色跳過普通技的收招幀直接接續下一招。這是連段的核心機制。',
     'category': '基本知識', 'order_rank': 4},

    # 帳號相關
    {'question': '如何修改密碼？',
     'answer': '登入後前往「個人頁面」→「設定」，在設定頁面中可以修改密碼。新密碼需至少8個字元。',
     'category': '帳號問題', 'order_rank': 1},
    {'question': '忘記密碼怎麼辦？',
     'answer': '目前請透過「客服票務」提交申請，說明您的帳號電子郵件，管理員將協助您重設密碼。',
     'category': '帳號問題', 'order_rank': 2},
    {'question': '如何刪除帳號？',
     'answer': '請透過「客服票務」提交帳號刪除申請，管理員將在3個工作天內處理。',
     'category': '帳號問題', 'order_rank': 3},

    # 資料問題
    {'question': '我發現幀數資料有誤，該如何回報？',
     'answer': '請前往「客服」→「提交票務」，將類別選擇「資料錯誤」（data_error），並詳細說明角色名稱、招式名稱與正確的幀數數值。我們會盡快核實並更新。',
     'category': '資料問題', 'order_rank': 1},
    {'question': '玩家排名資料是如何取得的？',
     'answer': '目前排名資料為測試用範例資料，未來將整合實際排位積分來源。若您希望新增自己的排名資料，請透過帳號中的「玩家資料」功能提交。',
     'category': '資料問題', 'order_rank': 2},
    {'question': '為什麼某些招式沒有完整幀數資料？',
     'answer': 'SF6目前僅有隆、肯、路克三位角色具有完整幀數資料。其他角色的資料將持續補充更新。若您有特定角色的幀數資料，歡迎透過票務提交協助貢獻！',
     'category': '資料問題', 'order_rank': 3},

    # 功能使用
    {'question': '典藏功能如何使用？',
     'answer': '在角色頁面或招式頁面，點擊愛心圖示即可將該項目加入您的典藏。前往「典藏」頁面可查看所有已收藏的角色與招式。需要登入才能使用此功能。',
     'category': '功能說明', 'order_rank': 1},
    {'question': '幀數篩選如何使用？',
     'answer': '前往「查詢」→「幀數篩選」，可使用多種條件同時篩選：角色、招式類型、起手幀範圍、格擋優劣幀範圍等。所有條件以AND邏輯組合，讓您快速找到符合需求的招式。',
     'category': '功能說明', 'order_rank': 2},
]


def seed_faq():
    for data in FAQ_DATA:
        exists = FAQ.query.filter_by(question=data['question']).first()
        if not exists:
            faq = FAQ(**data)
            db.session.add(faq)
    db.session.commit()
