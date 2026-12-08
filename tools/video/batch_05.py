"""Lot 5 du playbook Kwemou (phase 1) : angle « croyance » (K7 et K4, jamais publiées en entier à cause des
échecs TikTok du 06/12 ; puis K3, K5, K2), format « citation + relance » ; + angle « premier pas »
(guide, section 2 : tout le monde veut venir, personne n'ose inviter). Publiés les 10 et 11/12/2026
(TikTok en reels, Instagram en stories)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kwemou_video import video

MUSIC = "/home/claude/streetsweeper-cards/tools/tiktok/music"
OUT = "/home/claude/kwemou-visuels/videos/2026-12"
os.makedirs(OUT, exist_ok=True)

# Méthode en 5 temps (banque, section 2). Preuve seulement quand elle est réelle et écrite dans la banque :
# K5 = règles de confiance, K2 = fonctionnement réel (déjà dits au temps 4) ; K7, K4, K3 s'arrêtent au temps 4.
CROYANCES = [
    ("croyance-K7d",
     "« Les autres familles ne sont pas comme nous. » Vous les avez **rencontrées** ?",
     ["On juge souvent des familles qu’on n’a jamais **vues**.",
      "Les enfants, eux, ne font pas le **tri**.",
      "Ils jouent ensemble, et leur amitié entraîne celle des **parents**."]),
    ("croyance-K4d",
     "« Ils apprendront la langue plus tard. » Plus tard, avec **qui** ?",
     ["Plus tard, il n’y a souvent plus personne avec qui la **parler**.",
      "Une langue se garde en la parlant avec d’autres enfants, **maintenant**.",
      "L’enfant parle la langue de ses copains. Sans copain qui la parle, il répond en **français**."]),
    ("croyance-K3d",
     "« Il n’y a pas d’autres familles africaines près de chez moi. » **Vraiment** ?",
     ["On ne les voit pas, parce que rien ne les **réunit**.",
      "Elles sont souvent à quelques rues, avec la même **envie**.",
      "On se croise aux mariages, aux deuils, aux tontines. Jamais avec les **enfants**."]),
    ("croyance-K5d",
     "« Je ne veux pas exposer mes enfants sur une appli. » Nous non **plus**.",
     ["Sur Kwemou, ce sont les parents qui sont **membres**.",
      "Les enfants n’ont pas de compte. Aucune photo d’enfant n’est **publique**.",
      "Le lieu exact n’est visible que par les familles acceptées. Aucune donnée n’est **vendue**."]),
    ("croyance-K2d",
     "« Je n’ai pas le temps d’organiser une sortie. » Vous n’avez pas à le **faire**.",
     ["On n’a pas besoin d’organiser pour en **profiter**.",
      "Vous pouvez rejoindre la sortie d’une autre **famille**.",
      "Une famille propose, les autres viennent. Un parc ou un goûter **suffit**."]),
]

ANGLE_F = {  # le premier pas : tout le monde veut venir, personne n'ose inviter
    "id": "F-premier-pas",
    "slides": [
        "Sur Kwemou, une famille propose une sortie. Les autres demandent à **venir**.",
        "Le lieu exact n’est visible que par les familles que vous **acceptez**.",
        "Un parc ou un goûter **suffit**.",
    ],
    "hooks": [
        "Vous attendez qu’une autre famille vous **invite** ? Elle attend peut-être la même chose.",
        "La première sortie entre familles commence toujours par quelqu’un qui **ose**.",
        "Inviter une famille qu’on connaît à peine ? Un parc et un goûter **suffisent**.",
        "Un samedi au parc, des familles, des enfants qui jouent. Tout commence par une **invitation**.",
        "Personne n’ose inviter. Alors personne ne se **voit**.",
    ],
}

TRACKS = ["19-20240126.m4a", "01-20140214.m4a", "02-20190307.m4a", "03-20190314.m4a", "06-20210503.m4a"]

if __name__ == "__main__":
    made = []
    for i, (angle, hook, slides) in enumerate(CROYANCES, 1):
        name = f"kw-lot05-{angle}.mp4"
        video(hook, slides, os.path.join(OUT, name), track=os.path.join(MUSIC, TRACKS[i - 1]))
        made.append({"fichier": name, "angle": angle[:-1], "accroche": hook.replace("**", "")})
        print("ok", name, flush=True)
    for i, hook in enumerate(ANGLE_F["hooks"], 1):
        name = f"kw-lot05-{ANGLE_F['id']}-{i}.mp4"
        video(hook, ANGLE_F["slides"], os.path.join(OUT, name), track=os.path.join(MUSIC, TRACKS[i - 1]))
        made.append({"fichier": name, "angle": ANGLE_F["id"], "accroche": hook.replace("**", "")})
        print("ok", name, flush=True)
    json.dump(made, open(os.path.join(OUT, "lot05.json"), "w"), ensure_ascii=False, indent=1)
