#!/usr/bin/env python3
"""Download the Commons photos used by index.html into assets/img/. Run in the site folder."""
import os, urllib.request, urllib.parse
FILES = {
 "switch.jpg":   "EthernetSwitch.jpg",
 "sfp.jpg":      "SFP_board_2.jpg",
 "rf-coax.jpg":  "RF_connector_comparison,_BNC,_N,_7-16_DIN,_SMA.jpg",
 "plc-panel.jpg":"Programmable_logic_controller.jpg",
 "rfid.jpg":     "13.56MHz_RFID_tags.jpg",
}
os.makedirs("assets/img", exist_ok=True)
for out, name in FILES.items():
    url = "https://commons.wikimedia.org/wiki/Special:FilePath/" + urllib.parse.quote(name) + "?width=1200"
    req = urllib.request.Request(url, headers={"User-Agent": "iSmartSite/1.0 (https://ismartgcc.com; support@iSmartGCC.com)"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r, open("assets/img/" + out, "wb") as f:
            f.write(r.read())
        print("OK  ", out)
    except Exception as e:
        print("FAIL", out, e)
