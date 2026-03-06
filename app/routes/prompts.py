from flask import Blueprint, flash, redirect, render_template, request, url_for

from app import db
from app.models import Prompt

prompts_bp = Blueprint("prompts", __name__, url_prefix="/prompts")


@prompts_bp.route("/")
def list_prompts():
    search = request.args.get("search", "")
    category = request.args.get("category", "")

    query = Prompt.query

    if search:
        query = query.filter(
            Prompt.title.ilike(f"%{search}%")
            | Prompt.content.ilike(f"%{search}%")
            | Prompt.tags.ilike(f"%{search}%")
        )

    if category:
        query = query.filter(Prompt.category == category)

    prompts = query.order_by(Prompt.updated_at.desc()).all()

    categories = (
        db.session.query(Prompt.category)
        .filter(Prompt.category.isnot(None), Prompt.category != "")
        .distinct()
        .all()
    )
    categories = [c[0] for c in categories]

    return render_template(
        "prompts/list.html",
        prompts=prompts,
        categories=categories,
        search=search,
        selected_category=category,
    )


@prompts_bp.route("/new", methods=["GET", "POST"])
def create():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        content = request.form.get("content", "").strip()
        category = request.form.get("category", "").strip()
        tags = request.form.get("tags", "").strip()

        if not title or not content:
            flash("Título e conteúdo são obrigatórios.", "danger")
            return render_template(
                "prompts/form.html",
                prompt=None,
                title=title,
                content=content,
                category=category,
                tags=tags,
            )

        prompt = Prompt(
            title=title,
            content=content,
            category=category or None,
            tags=tags or None,
        )
        db.session.add(prompt)
        db.session.commit()

        flash("Prompt criado com sucesso!", "success")
        return redirect(url_for("prompts.view", id=prompt.id))

    return render_template(
        "prompts/form.html",
        prompt=None,
        title="",
        content="",
        category="",
        tags="",
    )


@prompts_bp.route("/<int:id>")
def view(id):
    prompt = Prompt.query.get_or_404(id)
    return render_template("prompts/view.html", prompt=prompt)


@prompts_bp.route("/<int:id>/edit", methods=["GET", "POST"])
def edit(id):
    prompt = Prompt.query.get_or_404(id)

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        content = request.form.get("content", "").strip()
        category = request.form.get("category", "").strip()
        tags = request.form.get("tags", "").strip()

        if not title or not content:
            flash("Título e conteúdo são obrigatórios.", "danger")
            return render_template(
                "prompts/form.html",
                prompt=prompt,
                title=title,
                content=content,
                category=category,
                tags=tags,
            )

        prompt.title = title
        prompt.content = content
        prompt.category = category or None
        prompt.tags = tags or None
        db.session.commit()

        flash("Prompt atualizado com sucesso!", "success")
        return redirect(url_for("prompts.view", id=prompt.id))

    return render_template(
        "prompts/form.html",
        prompt=prompt,
        title=prompt.title,
        content=prompt.content,
        category=prompt.category or "",
        tags=prompt.tags or "",
    )


@prompts_bp.route("/<int:id>/delete", methods=["POST"])
def delete(id):
    prompt = Prompt.query.get_or_404(id)
    db.session.delete(prompt)
    db.session.commit()
    flash("Prompt excluído com sucesso!", "success")
    return redirect(url_for("prompts.list_prompts"))
