import os

LINES = [
    "SAME FACE: paste FACE+STYLE verbatim; change {slots} only.",
    "FACE—Mara,34:long oval,tapered chin;wide-set almond brown eyes,1-width apart,straight low brows;straight nose,upturned tip;thin upper/full lower lip;olive skin,pores,nose freckles;centre-part black hair,straight hairline;mole under right eye,scar in left brow.",
    "STYLE+LIGHT:35mm film,fine grain,matte skin;teal shadows/amber highlights,red accent;soft 3200K key 45° camera-left;cool 5600K rim back-right;low contrast,lifted blacks,no HDR/retouch.",
    "TEMPLATE:[FACE]+[STYLE],{POSE=stand,gaze lens}{WARDROBE=dark coat}{CAMERA=85mm f/2.8 eye-level waist-up}{SCENE=grey wall};swap slots only,fix seed;new character=swap FACE.",
    "SCENES(same Mara/locks):1 rainy market,wet coat 2 dawn train,reading 3 desert noon—ambient never overrides key/rim.",
    "CHECK,reject any fail:almond wide-set eyes,low brows;mole/scar/freckles present;nose/lips undrifted;5-finger hands;key left,rim back-right;no palette creep;fine grain,no noise,skin not plastic.",
]


def main():
    text = "\n".join(LINES)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)


if __name__ == "__main__":
    main()
