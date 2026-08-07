import sys
import json
from coloraide import Color as Base
from coloraide.spaces.hct import HCT
from coloraide.distance.delta_e_hct import DEHCT
from coloraide.gamut.fit_hct_chroma import HCTChroma

def badArguments():
    sys.stdout.write("""\
Bad arguments.
Try 'phx-tonal-palette --help' for command structure.
""")
    sys.exit(1)

if len(sys.argv) < 2:
    badArguments()

if sys.argv[1] == "--version":
    sys.stdout.write("PHX-TONAL-PALETTE v1.0.3\n")
    sys.exit(0)

if sys.argv[1] == "--help":
    sys.stdout.write("""\
PHX-TONAL-PALETTE
sRGB/Display P3/Rec 2020 tonal palette based on Material You tones in HCT space.

Command structure:
    phx-tonal-palette HCT_HUE HCT_CHROMA
    phx-tonal-palette --version
    phx-tonal-palette --help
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
    "display_p3": [Color.layer([foreground.clone().set("alpha", opacity), background], blend="normal", space="xyz-d65").convert("display-p3").fit(method= "hct-chroma", jnd= 0.0).to_dict() for opacity in opacities],
    "rec_2020": [Color.layer([foreground.clone().set("alpha", opacity), background], blend="normal", space="xyz-d65").convert("rec2020").fit(method= "hct-chroma", jnd= 0.0).to_dict() for opacity in opacities],
    "hct": [Color.layer([foreground.clone().set("alpha", opacity), background], blend="normal", space="xyz-d65").convert("hct").fit(method= "hct-chroma", jnd= 0.0).to_dict() for opacity in opacities],
}

json.dump(palette, sys.stdout)
sys.exit(0)
