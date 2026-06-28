from app.models.support import VALID_TRANSITIONS
from app.extensions import db


def transition_status(ticket, new_status):
    """強制執行票務狀態機轉換。無效轉換時拋出 ValueError。"""
    allowed = VALID_TRANSITIONS.get(ticket.status, ())
    if new_status not in allowed:
        raise ValueError(
            f'無效的狀態轉換：{ticket.status} → {new_status}。'
            f'允許的轉換：{allowed}'
        )
    ticket.status = new_status
    db.session.commit()
    return ticket
