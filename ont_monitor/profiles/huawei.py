import re
from .base import Profile,mask_mac
def _f(pat,text):
    m=re.search(pat,text or "",re.I); return float(m.group(1)) if m else None
def _i(pat,text):
    m=re.search(pat,text or "",re.I); return int(m.group(1)) if m else None
class HuaweiProfile(Profile):
    """Huawei ONT (teruji format output HG8145X6-10). Read-only commands only."""
    name="huawei"
    commands=["display optic","display pon statistics","display wifi associate","display ip neigh","display sysinfo"]
    def parse(self,out,mask=True):
        optic=out.get("display optic",""); pon=out.get("display pon statistics",""); sys=out.get("display sysinfo","")
        volt=_f(r"Voltage[^:\n]*:\s*([-\d.]+)",optic)
        if volt and volt>100: volt=round(volt/1000,2)
        mac_ip={}
        for line in out.get("display ip neigh","").splitlines():
            m=re.match(r"^\s*(LAN\d+|SSID\d+|VOIP)\s+\S+\s+\d+\s+([0-9A-Fa-f:]{17})\s+(\d+\.\d+\.\d+\.\d+)",line)
            if m: mac_ip[m.group(2).upper()]=m.group(3)
        clients=[]; band="2.4GHz"
        for line in out.get("display wifi associate","").splitlines():
            if "5GHz" in line: band="5GHz"; continue
            if "2.4GHz" in line: band="2.4GHz"; continue
            m=re.match(r"^\s*([0-9A-Fa-f:]{17})\s+(\S+)\s+(\d+)\s+(\S+)\s+(\S+)",line)
            if m:
                mac=m.group(1).upper()
                clients.append({"mac":mask_mac(mac) if mask else mac,"ssid":m.group(2),"band":band,
                    "uptime_sec":int(m.group(3)),"tx_rate":m.group(4),"rx_rate":m.group(5),"ip":mac_ip.get(mac,"")})
        rx=_f(r"RxPower[^:\n]*:\s*([-\d.]+)",optic)
        return {"online":True,"profile":self.name,
          "optic":{"rx_power":rx,"tx_power":_f(r"TxPower[^:\n]*:\s*([-\d.]+)",optic),
                   "temp":_f(r"Temperature[^:\n]*:\s*([-\d.]+)",optic),"voltage":volt},
          "pon":{"bip_err":_i(r"Bip err\s*:\s*(\d+)",pon),"dropped":_i(r"Dropped packets\s*:\s*(\d+)",pon),
                 "rx_octets":_i(r"Rx octets\s*:\s*(\d+)",pon),"tx_octets":_i(r"Tx octets\s*:\s*(\d+)",pon)},
          "system":{"cpu_pct":_f(r"CpuUsed\s*=\s*([\d.]+)",sys),"mem_pct":_f(r"MemUsed\s*=\s*([\d.]+)",sys)},
          "wifi_clients":clients}
PROFILES={"huawei":HuaweiProfile}
