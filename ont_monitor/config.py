import os
def _load_env(path=".env"):
    try:
        for line in open(path,encoding="utf-8"):
            line=line.strip()
            if line and not line.startswith("#") and "=" in line:
                k,v=line.split("=",1); os.environ.setdefault(k.strip(),v.strip().strip('"').strip("'"))
    except FileNotFoundError: pass
class Config:
    def __init__(self):
        _load_env()
        self.demo=os.getenv("DEMO_MODE","0")=="1"
        self.host=os.getenv("ONT_HOST","192.168.1.1"); self.port=int(os.getenv("ONT_PORT","23"))
        self.username=os.getenv("ONT_USERNAME",""); self.password=os.getenv("ONT_PASSWORD","")
        self.profile=os.getenv("ONT_PROFILE","huawei")
        self.poll_interval=max(15,int(os.getenv("POLL_INTERVAL","60")))
        self.bind_host=os.getenv("BIND_HOST","127.0.0.1"); self.bind_port=int(os.getenv("BIND_PORT","8080"))
        self.mask_mac=os.getenv("MASK_MAC","1")=="1"
