import json
import time
import os

def load_matrix_endpoints():
    try:
        with open("blackcorp_edge_manifest.json", r") as f:
            data = json.load(f)
        nodes = data.get("graph", {}).get("nodes", {})
        return [v["properties"]["ipc_binding"] for k, v in nodes.items() if "ipc_binding" in v.get("properties", {})]
    except Exception as e:
        print(f"[-] Topology read error: {e}")
        return []

def stream_pipeline():
    print("*ŞrÒ6öçF–çV—G’¶W&æVÂÆör—R7–æ6‡&öæ—¦F–öâFVÖöâ7F—fRâ"¢VæGö–çG2ÒÆöEöÖG&•…öVæGö–çG2‚¢&–çB†B/	ÙJR&÷VæBFò¶ÆVâ†VæGö–çG2—ÒÖG&—‚VæGö–çG2f–ÇV6––òG'W7B6÷&RVæv–æRâ"¢F&vWEöÆörÒ"âöæöFUö–çfVçF÷'’æÆör ¢–bæ÷B÷2çF‚æW†—7G2‡F&vWEöÆör“ ¢v—F‚÷Vâ‡F&vWEöÆörÂ'r"’2c¢bçw&—FR‚/	ÙˆÒ–æ—F–Æ—¦F–öâÆör6†V6·ö–çBåÆâ"¢v—F‚÷Vâ‡F&vWEöÆörÂ'""’2c ¢bç6VV²ƒÂ÷2å4TTµôTäB¢G'“ ¢v†–ÆRG'VS ¢Æ–æRÒbç&VFÆ–æR‚¢–bæ÷BÆ–æS ¢F–ÖRç6ÆVWƒãR¢6öçF–çVP¢6ÆVåöÆ–æRÒÆ–æRç7G&—‚¢–b6ÆVåöÆ–æS ¢&–çB†B/	Ùˆ7–æ6–ær6¶WB²¶6ÆVåöÆ–æU³£C×ÒâââÒÓâF—7G&–'WFVBw&–B"¢W†6WB¶W–&ö&D–çFW''WC ¢&–çB‚%Æâò6öçF–çV—G’¶W&æVÂ—R7–æ26WVVæ6R7W7VæFVB6fVÇ’â" ¦–bõöæÖUõòÓÒuõöÖ–åõòs ¢7G&VÕõ÷—VÆ–æR‚