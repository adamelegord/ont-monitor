import pathlib
from ont_monitor.profiles.huawei import HuaweiProfile
F=pathlib.Path(__file__).parent/"fixtures"
def test_parse():
    out={"display optic":(F/"huawei_optic.txt").read_text(),
         "display pon statistics":(F/"huawei_pon.txt").read_text(),
         "display wifi associate":(F/"huawei_wifi.txt").read_text(),
         "display ip neigh":(F/"huawei_neigh.txt").read_text(),
         "display sysinfo":(F/"huawei_sysinfo.txt").read_text()}
    d=HuaweiProfile().parse(out)
    assert d["optic"]["rx_power"]==-19.42 and d["optic"]["voltage"]==3.3
    assert d["pon"]["dropped"]==3 and d["system"]["cpu_pct"]==12
    assert len(d["wifi_clients"])==2
    assert d["wifi_clients"][0]["mac"].endswith("xx:xx:xx")
    assert d["wifi_clients"][0]["ip"]=="192.168.1.10"
    assert d["wifi_clients"][1]["band"]=="5GHz"
