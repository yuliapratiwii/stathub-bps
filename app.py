from config import Config
from scraper import scrape_news
from flask import Flask, render_template, redirect, url_for, flash, request
from models import db, News, SyncLog
from api_service import get_static_tables, get_table_detail

app = Flask(__name__)
app.secret_key = "stathub-secret-key"

app.config.from_object(Config)

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route("/")
def home():

    total_news = News.query.count()

    last_sync = SyncLog.query.order_by(
        SyncLog.id.desc()
    ).first()

    latest_news = News.query.order_by(
        News.id.desc()
    ).limit(5).all()

    api_data = get_static_tables()

    total_dataset = api_data["info"].get("total", 0)

    latest_dataset = api_data["tables"][:5]

    return render_template(

        "index.html",

        total_news=total_news,
        last_sync=last_sync,
        latest_news=latest_news,

        total_dataset=total_dataset,
        latest_dataset=latest_dataset

    )

@app.route("/news/update")
def update_news():

    news = scrape_news()

    jumlah_baru = 0

    for item in news:

        cek = News.query.filter_by(url=item["url"]).first()

        if not cek:

            berita = News(
                title=item["title"],
                publish_date=item["time"],
                url=item["url"]
            )

            db.session.add(berita)
            jumlah_baru += 1

    db.session.commit()
    log = SyncLog(
    new_news=jumlah_baru
)
    db.session.add(log)

    db.session.commit()

    if jumlah_baru > 0:
        flash(
            f"Berhasil! {jumlah_baru} berita baru ditambahkan.",
            "success"
        )
    else:
        flash(
            "Sinkronisasi selesai. Tidak ada berita baru.",
            "info"
        )

    return redirect(url_for("news"))

@app.route("/news")
def news():

    keyword = request.args.get("keyword", "")

    query = News.query

    if keyword:
        query = query.filter(
            News.title.ilike(f"%{keyword}%")
        )

    news_list = query.order_by(
        News.id.desc()
    ).all()

    total_news = News.query.count()

    last_sync = SyncLog.query.order_by(
        SyncLog.id.desc()
    ).first()

    return render_template(
        "news.html",
        news_list=news_list,
        total_news=total_news,
        keyword=keyword,
        last_sync=last_sync
    )


@app.route("/news/delete/<int:id>")
def delete_news(id):

    berita = News.query.get_or_404(id)

    db.session.delete(berita)
    db.session.commit()

    flash("Berita berhasil dihapus.", "success")

    return redirect(url_for("news"))

@app.route("/api")
def api():

    page = request.args.get("page", 1, type=int)
    keyword = request.args.get("keyword", "")

    response = get_static_tables(page, keyword)

    info = response["info"]
    tables = response["tables"]

    return render_template(

        "api.html",

        tables=tables,
        keyword=keyword,

        current_page=info.get("page", 1),
        total_pages=info.get("pages", 1),
        total_dataset=info.get("total", len(tables))

    )

@app.route("/api/detail/<int:table_id>")
def api_detail(table_id):

    detail = get_table_detail(table_id)

    print(type(detail))
    print(detail.keys())

    return render_template(
        "detail_api.html",
        detail=detail
    )

@app.route("/about")
def about():

    return render_template("about.html")
if __name__ == "__main__":
    app.run(debug=True)