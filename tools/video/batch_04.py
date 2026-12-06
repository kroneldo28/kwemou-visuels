"""Lot 4 du playbook Kwemou (phase 1) : angle « croyance » (K2, K4, K6, K7 testées une seule fois, en question ;
K1 en question avec sa preuve validée) + angle « monde » (guide, section 2 : la diaspora partout dans le monde,
pas seulement en Europe). Publiés les 08 et 09/12/2026 (TikTok en reels, Instagram en stories)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kwemou_video import video

MUSIC = "/home/claude/streetsweeper-cards/tools/tiktok/music"
OUT = "/home/claude/kwemou-visuels/videos/2026-12"
os.makedirs(OUT, exist_ok=True)

# Méthode en 5 temps (banque, section 2). Preuve seulement quand elle est réelle et écrite dans la banque :
# K2, K6 = fonctionnement réel de Kwemou (déjà dit au temps 4) ; K4, K7 s'arrêtent au temps 4 ;
# K1 garde la preuve validée par Ronel le 02/12 (Futuroscope), au discours indirect.
CROYANCES = [
    ("croyance-K2c",
     "Pas le temps d’organiser une **sortie** ?",
     ["Vous n’avez pas besoin d’organiser pour en **profiter**.",
      "Vous pouvez rejoindre la sortie d’une **autre famille**.",
      "Une famille propose, les autres viennent. Un parc ou un goûter **suffit**."]),
    ("croyance-K4c",
     "Vos enfants apprendront la langue **plus tard** ?",
     ["Plus tard, il n’y a plus **personne** avec qui la parler.",
      "Une langue se garde en la parlant avec d’autres **enfants**.",
      "L’enfant parle la langue de ses copains. Sans copain qui la parle, il répond **en français**."]),
    ("croyance-K6c",
     "Encore une appli sur votre **téléphone** ?",
     ["Kwemou n’est pas un **réseau social**.",
      "C’est une appli qu’on **ferme** pour aller dehors.",
      "Ni fil ni likes : elle sert à se donner **rendez-vous**."]),
    ("croyance-K7c",
     "Vous pensez que les autres familles ne sont pas **comme vous** ?",
     ["On juge des familles qu’on n’a jamais **rencontrées**.",
      "Les enfants, eux, ne font pas le **tri**.",
      "Ils jouent d’abord. Et leur amitié entraîne celle des **parents**."]),
    ("croyance-K1c",
     "Vos enfants ont des copains à l’école. Est-ce **suffisant** ?",
     ["Rarement des copains qui vivent la même **double culture**.",
      "Un enfant a besoin des deux : ses copains de classe et des copains qui lui **ressemblent**.",
      "Sinon, ce qu’il ne vit qu’à la maison finit par lui paraître **bizarre**.",
      "Après un week-end entre deux familles, le fils de notre fondateur a demandé quand il reverrait son **copain**."]),
]

ANGLE_E = {  # la diaspora partout dans le monde, pas seulement en Europe
    "id": "E-monde",
    "slides": [
        "En Afrique comme dans la diaspora, des familles cherchent la **même chose**.",
        "Sur Kwemou, une famille propose une sortie, dans sa ville ou là où elle **voyage**.",
        "Kwemou est ouvert à toutes les familles et à **tous les pays**.",
    ],
    "hooks": [
        "La diaspora africaine ne s’arrête pas à **l’Europe**.",
        "Où que vous viviez, vos enfants ont besoin de copains qui leur **ressemblent**.",
        "En vacances dans une autre ville ? Des familles africaines y vivent **aussi**.",
        "Montréal, Berlin, Douala ou Lyon : nos enfants grandissent **partout**.",
        "Vous avez déménagé loin de la famille ? Vos enfants peuvent en trouver une **autre**.",
    ],
}

TRACKS = ["14-20231225.m4a", "15-20231230.m4a", "16-20231231.m4a", "17-20240118.m4a", "18-20240125.m4a"]

if __name__ == "__main__":
    made = []
    for i, (angle, hook, slides) in enumerate(CROYANCES, 1):
        name = f"kw-lot04-{angle}.mp4"
        video(hook, slides, os.path.join(OUT, name), track=os.path.join(MUSIC, TRACKS[i - 1]))
        made.append({"fichier": name, "angle": angle[:-1], "accroche": hook.replace("**", "")})
        print("ok", name, flush=True)
    for i, hook in enumerate(ANGLE_E["hooks"], 1):
        name = f"kw-lot04-{ANGLE_E['id']}-{i}.mp4"
        video(hook, ANGLE_E["slides"], os.path.join(OUT, name), track=os.path.join(MUSIC, TRACKS[i - 1]))
        made.append({"fichier": name, "angle": ANGLE_E["id"], "accroche": hook.replace("**", "")})
        print("ok", name, flush=True)
    json.dump(made, open(os.path.join(OUT, "lot04.json"), "w"), ensure_ascii=False, indent=1)
