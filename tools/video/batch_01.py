"""Lot 1 du playbook Kwemou (phase 1) : 2 angles x 5 accroches, publiés les 02 et 03/12/2026."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kwemou_video import video

MUSIC = "/home/claude/streetsweeper-cards/tools/tiktok/music"
OUT = "/home/claude/kwemou-visuels/videos/2026-12"
os.makedirs(OUT, exist_ok=True)

ANGLE_A = {  # l'enfant qui a besoin de copains qui lui ressemblent
    "id": "A-copains",
    "slides": [
        "Des familles africaines vivent dans la **même ville** sans jamais se croiser.",
        "Les adultes se voient aux mariages et aux tontines. Les enfants, eux, restent dans leur coin.",
        "Sur Kwemou, une famille propose une **sortie**. D’autres familles viennent avec leurs enfants.",
        "Un parc, un goûter, un musée. Et des enfants qui demandent **quand on se revoit**.",
    ],
    "hooks": [
        "Vos enfants ont-ils un copain qui leur **ressemble** ?",
        "Les parents de la diaspora ne manquent pas d’amis. Ils manquent d’amis avec des **enfants du même âge**.",
        "Dans la classe de votre enfant, combien d’enfants lui **ressemblent** ?",
        "On se voit aux mariages, aux deuils, aux tontines. Et nos **enfants**, ils se voient quand ?",
        "Tout le monde veut venir. **Personne n’ose inviter.**",
    ],
}

ANGLE_B = {  # la langue qui saute une génération
    "id": "B-langue",
    "slides": [
        "Une langue se transmet à table, en jouant, en se **disputant** entre cousins.",
        "Sans d’autres enfants pour la parler, elle devient la langue des **parents**.",
        "Sur Kwemou, des familles africaines se retrouvent pour que les enfants **grandissent ensemble**.",
    ],
    "hooks": [
        "Une langue peut disparaître d’une famille en **une seule génération**.",
        "Vos enfants parlent-ils la langue de leurs **grands-parents** ?",
        "Le jour où votre enfant ne comprend plus sa **grand-mère** au téléphone.",
        "Une langue ne s’apprend pas sur une appli. Elle s’apprend avec des **copains**.",
        "Votre enfant comprend tout, mais vous répond en **français** ?",
    ],
}

TRACKS = ["01-20140214.m4a", "03-20190314.m4a", "02-20190307.m4a", "05-20210321.m4a", "06-20210503.m4a"]

if __name__ == "__main__":
    made = []
    for angle in (ANGLE_A, ANGLE_B):
        for i, hook in enumerate(angle["hooks"], 1):
            name = f"kw-{angle['id']}-{i}.mp4"
            out = os.path.join(OUT, name)
            video(hook, angle["slides"], out, track=os.path.join(MUSIC, TRACKS[i - 1]))
            made.append({"fichier": name, "angle": angle["id"], "accroche": hook.replace("**", "")})
            print("ok", name, flush=True)
    json.dump(made, open(os.path.join(OUT, "lot01.json"), "w"), ensure_ascii=False, indent=1)
