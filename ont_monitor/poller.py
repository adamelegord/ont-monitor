import threading,time
from .telnet_client import TelnetClient
from .profiles.huawei import PROFILES
from .mock import demo_status
class Poller:
    def __init__(self,cfg):
        self.cfg=cfg; self.lock=threading.Lock(); self.cache=None; self.cache_at=0; self.failures=0
    def status(self,force=False):
        if self.cfg.demo: return demo_status()
        now=time.time()
        with self.lock:
            if self.cache and not force and now-self.cache_at<self.cfg.poll_interval: return self.cache
            profile=PROFILES[self.cfg.profile]()
            tn=TelnetClient(self.cfg.host,self.cfg.port,self.cfg.username,self.cfg.password)
            try:
                tn.connect(); out={c:tn.cmd(c) for c in profile.commands}
                data=profile.parse(out,mask=self.cfg.mask_mac); self.failures=0
            except Exception as e:
                self.failures+=1
                data={"online":False,"error":str(e),"optic":{},"pon":{},"system":{},"wifi_clients":[]}
            finally: tn.close()
            data["updated_at"]=time.strftime("%H:%M:%S")
            self.cache,self.cache_at=data,now; return data
