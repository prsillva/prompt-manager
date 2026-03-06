from flask import Blueprint, render_template

from app.models import Prompt

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def index():
    total_prompts = Prompt.query.count()
    recent_prompts = Prompt.query.order_by(Prompt.created_at.desc()).limit(5).all()
    return render_template(
        "index.html", total_prompts=total_prompts, recent_prompts=recent_prompts
    )
