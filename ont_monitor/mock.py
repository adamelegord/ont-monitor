import time
def demo_status():
    return {"online":True,"demo":True,"profile":"huawei (demo)","updated_at":time.strftime("%H:%M:%S"),
      "optic":{"rx_power":-19.4,"tx_power":2.1,"temp":46.0,"voltage":3.3},
      "pon":{"bip_err":0,"dropped":0,"rx_octets":123456789,"tx_octets":98765432},
      "system":{"cpu_pct":12.0,"mem_pct":38.0},
      "wifi_clients":[
        {"mac":"AA:BB:CC:xx:xx:xx","ssid":"HomeWiFi","band":"5GHz","uptime_sec":7200,"tx_rate":"866","rx_rate":"866","ip":"192.168.1.10"},
        {"mac":"DD:EE:FF:xx:xx:xx","ssid":"HomeWiFi","band":"2.4GHz","uptime_sec":3600,"tx_rate":"144","rx_rate":"144","ip":"192.168.1.11"}]}
