import sys
import json
from coloraide import Color as Base
from coloraide.spaces.hct import HCT
from coloraide.distance.delta_e_hct import DEHCT
from coloraide.gamut.fit_hct_chroma import HCTChroma

def badArguments():
    sys.stdout.write("""\
Bad arguments.
Try 'phx-color-states --help' for command structure.
""")
    sys.exit(1)

if len(sys.argv) < 2:
    badArguments()

if sys.argv[1] == "--version":
    sys.stdout.write("PHX-COLOR-STATES v1.0.0\n")
    sys.exit(0)

if sys.argv[1] == "--help":
    sys.stdout.write("""\
PHX-COLOR-STATES
sRGB/Display P3/Rec 2020 color states palette based on Material You specifications in HCT space.

Command structure:
    phx-color-states BACKGROUND_HCT_HUE BACKGROUND_HCT_CHROMA FOREGROUND_HCT_HUE FOREGROUND_HCT_CHROMA
    phx-color-states --version
    phx-color-states --help
""")
    sys.exit(0)

if len(sys.argv) < 3:
    badArguments()

class Color(Base): ...

Color.register([HCT(), DEHCT(), HCTChroma()])

background = Color("hct", [sys.argv[1], sys.argv[2], sys.argv[3]])
foreground = Color("hct", [sys.argv[4], sys.argv[5], sys.argv[6]])
opacities = [0.08, 0.1, 0.16, 0.38]

palette = {
    "srgb": [Color.layer([foreground.clone().set("alpha", opacity), background], blend="normal", space="xyz-d65").convert("srgb").to_string(hex=True, fit={"method": "hct-chroma", "jnd": 0.0}) for opacity in opacities],
    "display-p3": [Color.layer([foreground.clone().set("alpha", opacity), background], blend="normal", space="xyz-d65").convert("display-p3").fit(method= "hct-chroma", jnd= 0.0).to_dict() for opacity in opacities],
    "rec2020": [Color.layer([foreground.clone().set("alpha", opacity), background], blend="normal", space="xyz-d65").convert("rec2020").fit(method= "hct-chroma", jnd= 0.0).to_dict() for opacity in opacities],
    "hct": [Color.layer([foreground.clone().set("alpha", opacity), background], blend="normal", space="xyz-d65").convert("hct").fit(method= "hct-chroma", jnd= 0.0).to_dict() for opacity in opacities],
}

json.dump(palette, sys.stdout)
sys.exit(0)
