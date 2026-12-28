const $=id=>document.getElementById(id);
async function load(force){const r=await fetch("/api/status"+(force?"?force=1":""));const d=await r.json();
$("online").textContent=d.online?"Online":"Offline";$("online").className=d.online?"good":"bad";
const rx=d.optic?.rx_power;$("rx").textContent=rx??"—";
$("rx").className=rx==null?"":(rx>=-25&&rx<=-15?"good":rx>=-28?"warn":"bad");
$("tx").textContent=d.optic?.tx_power??"—";$("temp").textContent=d.optic?.temp??"—";
$("sys").textContent=(d.system?.cpu_pct??"—")+"% / "+(d.system?.mem_pct??"—")+"%";
$("pon").textContent=(d.pon?.bip_err??"—")+" / "+(d.pon?.dropped??"—");
$("updated").textContent="update "+(d.updated_at||"");$("error").textContent=d.error||"";
$("clients").innerHTML=(d.wifi_clients||[]).map(c=>`<tr><td>${c.ip||"—"}</td><td>${c.mac}</td><td>${c.ssid}</td><td>${c.band}</td><td>${c.tx_rate}/${c.rx_rate}</td></tr>`).join("");}
$("refresh").onclick=()=>load(true);load();setInterval(load,(window.POLL_INTERVAL||60)*1000);
