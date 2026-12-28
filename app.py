from ont_monitor.config import Config
from ont_monitor.web import create_app
if __name__=="__main__":
    cfg=Config(); create_app(cfg).run(host=cfg.bind_host,port=cfg.bind_port)
