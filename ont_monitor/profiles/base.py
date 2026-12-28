class Profile:
    name="base"; commands=[]
    def parse(self,outputs): raise NotImplementedError
def mask_mac(mac):
    p=mac.split(":"); return ":".join(p[:3]+["xx","xx","xx"]) if len(p)==6 else mac
