# phx-color-states
sRGB/Display P3/Rec 2020 color states palette based on Material You specifications in HCT space.

## Install from Source
```bash
git clone https://github.com/andreapeverelli/phx-color-states.git
makepkg -si
```

## Install from Repository
```bash
# Add Repository to Pacman
sudo printf '[phx]\nServer = https://andreapeverelli.github.io/phx-repo/$arch\n' | sudo tee -a /etc/pacman.conf > /dev/null
wget -O /tmp/phx-repo-key.asc https://andreapeverelli.github.io/phx-repo/key.asc
sudo pacman-key --add /tmp/phx-repo-key.asc
sudo pacman-key --lsign-key CAF1FE155FED7B2F6E05EC6BD88ABED0A94852EC

# Update Repositories and install phx-tools
sudo pacman -Syy phx-color-states
```

## Usage
The main purpose is to be used from PHX-CLI generate:palette but it can also be run independently with this command:
```bash
phx-color-states < COLOR_PAIRS_JSON
```
COLOR_PAIRS_JSON structure:
[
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

