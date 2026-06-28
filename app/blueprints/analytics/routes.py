from flask import render_template
from flask_login import login_required
from app.blueprints.analytics import analytics_bp
from app.services import analytics_service as svc


@analytics_bp.route('/')
@login_required
def dashboard():
    return render_template(
        'analytics/dashboard.html',
        summary=svc.summary(),
        popularity=svc.character_popularity(),
        type_dist=svc.skill_type_distribution(),
        power=svc.character_power(),
        top_skills=svc.top_skills(),
        leaderboard=svc.player_leaderboard(),
        score_dist=svc.score_distribution(),
        support=svc.support_stats(),
    )
