from flask import Flask,jsonify,render_template,request
from .config import Config
from .poller import Poller
def create_app(cfg=None):
    cfg=cfg or Config(); poller=Poller(cfg)
    app=Flask(__name__,template_folder="../templates",static_folder="../static")
    @app.route("/")
    def index(): return render_template("index.html",demo=cfg.demo,interval=cfg.poll_interval)
    @app.route("/api/status")
    def status(): return jsonify(poller.status(force=request.args.get("force")=="1"))
    return app
