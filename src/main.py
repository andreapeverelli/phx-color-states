import sys
import json
from coloraide import Color as Base
from coloraide.spaces.hct import HCT
from coloraide.distance.delta_e_hct import DEHCT
from coloraide.gamut.fit_hct_chroma import HCTChroma

if len(sys.argv) > 1:
    if sys.argv[1] == "--version":
        sys.stdout.write("PHX-COLOR-STATES v2.0.0\n")
        sys.exit(0)

    if sys.argv[1] == "--help":
        sys.stdout.write("""\
PHX-COLOR-STATES
sRGB/Display P3/Rec 2020 color states palette based on Material You specifications in HCT space.

Command structure:
    phx-color-states < COLOR_PAIRS_JSON
    phx-color-states --version
    phx-color-states --help

COLOR_PAIRS_JSON structure:
[
    {
        "key": "BACKGROUND_ROLE_NAME/FOREGROUND_ROLE_NAME/THEME/CONTRAST",
        "background": {
            "h" => BACKGROUND_HUE_FLOAT,
            "c" => BACKGROUND_CHROMA_FLOAT,
            "t" => BACKGROUND_TONE_FLOAT
        },
        "foreground": {
            "h" => FOREGROUND_HUE_FLOAT,
            "c" => FOREGROUND_CHROMA_FLOAT,
            "t" => FOREGROUND_TONE_FLOAT
        }
    }
]
""")
        sys.exit(0)

class Color(Base): ...

Color.register([HCT(), DEHCT(), HCTChroma()])

pairs = json.load(sys.stdin)
opacities = [0.08, 0.1, 0.16, 0.38]

palette = {}

for pair in pairs:
    palette[pair["key"]] = []
    foreground = [pair["foreground"]["h"], pair["foreground"]["c"], pair["foreground"]["t"]]
    background = [pair["background"]["h"], pair["background"]["c"], pair["background"]["t"]]

    for opacity in opacities:
        palette[pair["key"]].append({
            "oklch":
                Color.layer(
                    [
                        Color("hct", foreground).set("alpha", opacity),
                        Color("hct", background)
                    ],
                    blend="normal",
                    space="xyz-d65"
                )
                    .convert("oklch")
                    .fit(method= "hct-chroma", jnd= 0.0)
                    .to_dict()["coords"],
            "srgb":
                Color.layer(
                    [
                        Color("hct", foreground).set("alpha", opacity),
                        Color("hct", background)
                    ],
                    blend="normal",
                    space="xyz-d65"
                )
                    .convert("srgb")
                    .to_string(hex=True, fit={"method": "hct-chroma", "jnd": 0.0}),
            "display-p3":
                Color.layer(
                    [
                        Color("hct", foreground).set("alpha", opacity),
                        Color("hct", background)
                    ],
                    blend="normal",
                    space="xyz-d65"
                )
                    .convert("display-p3")
                    .fit(method= "hct-chroma", jnd= 0.0)
                    .to_dict()["coords"],
            "rec2020":
                Color.layer(
                    [
                        Color("hct", foreground).set("alpha", opacity),
                        Color("hct", background)
                    ],
                    blend="normal",
                    space="xyz-d65"
                )
                    .convert("rec2020")
                    .fit(method= "hct-chroma", jnd= 0.0)
                    .to_dict()["coords"],
            "hct":
                Color.layer(
                        [
                            Color("hct", foreground).set("alpha", opacity),
                            Color("hct", background)
                        ],
                        blend="normal",
                        space="xyz-d65"
                )
                    .convert("hct")
                    .to_dict()["coords"],
        })

json.dump(palette, sys.stdout)
sys.exit(0)
