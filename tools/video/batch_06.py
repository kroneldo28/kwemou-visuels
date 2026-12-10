"""Lot 6 du playbook Kwemou (phase 1) : angle « croyance » (K6 la moins testée, K1 avec sa preuve réelle,
K7 et K4 dont les versions du 06/12 n'ont pas été publiées, K5) ; + angle « amitié entre enfants, moteur du
lien entre familles » (guide, section 2, jamais testé). Publiés les 12 et 13/12/2026
(TikTok en reels, Instagram en stories)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kwemou_video import video

MUSIC = "/home/claude/streetsweeper-cards/tools/tiktok/music"
OUT = "/home/claude/kwemou-visuels/videos/2026-12"
os.makedirs(OUT, exist_ok=True)

# Méthode en 5 temps (banque, section 2). Preuve seulement quand elle est réelle et écrite dans la banque :
# K1 = le week-end au Futuroscope (validé le 02/12, au discours indirect) ; K6 et K5 = fonctionnement réel et
# règles de confiance (dits aux temps 2 à 4) ; K7 et K4 s'arrêtent au temps 4.
CROYANCES = [
    ("croyance-K6e",
     "« Encore une appli de plus sur le téléphone. » Celle-ci, on la **ferme**.",
     ["Kwemou n’est pas un réseau **social**.",
      "Ni fil ni likes : l’appli sert à se donner **rendez-vous**.",
      "Ensuite, on la ferme, et tout se passe **dehors**."]),
    ("croyance-K1e",
     "« Mes enfants ont déjà des copains à l’école. » Des copains qui leur **ressemblent** ?",
     ["Des copains, oui. Rarement des copains qui vivent la même double **culture**.",
      "Un enfant a besoin des deux : ses copains de classe, et des copains qui lui **ressemblent**.",
      "Ce qu’il ne vit qu’à la maison, la langue, la cuisine, les fêtes, finit par lui paraître **bizarre**.",
      "Après un week-end au Futuroscope avec une autre famille, le fils de notre fondateur a demandé quand il reverrait son **copain**."]),
    ("croyance-K7e",
     "« Les autres familles ne sont pas comme nous. » On en reparle après un **goûter** ?",
     ["On juge souvent des familles qu’on n’a jamais **vues**.",
      "Les enfants, eux, ne font pas le **tri**.",
      "Ils jouent ensemble, et leur amitié entraîne celle des **parents**."]),
    ("croyance-K4e",
     "« Ils apprendront la langue plus tard. » C’est **maintenant** que ça se joue.",
     ["Plus tard, il n’y a souvent plus personne avec qui la **parler**.",
      "Une langue se garde en la parlant avec d’autres **enfants**.",
      "Sans copain qui la parle, l’enfant répond en **français**."]),
    ("croyance-K5e",
     "« Je ne veux pas exposer mes enfants sur une appli. » Vous avez **raison**.",
     ["Sur Kwemou, les enfants n’ont pas de compte. Ce sont les parents qui sont **membres**.",
      "Aucune photo d’enfant n’est **publique**.",
      "Le lieu exact n’est visible que par les familles acceptées, et aucune donnée n’est **vendue**."]),
]

ANGLE_G = {  # l'amitié entre enfants comme moteur du lien entre familles
    "id": "G-amitie",
    "slides": [
        "Sur Kwemou, une famille propose une sortie. D’autres viennent avec leurs **enfants**.",
        "Les enfants jouent. Les parents se **parlent**.",
        "Et la fois suivante, ce sont les enfants qui **demandent**.",
    ],
    "hooks": [
        "Les enfants deviennent copains avant que les parents se soient **présentés**.",
        "Quelques familles. Une ville. Un après-midi. Des enfants qui demandent quand on se **revoit**.",
        "Vos enfants ont-ils un copain chez qui ils réclament **d’aller** ?",
        "Entre familles, ce sont souvent les enfants qui font le premier **pas**.",
        "On vient pour les enfants. On revient pour les **parents**.",
    ],
}

TRACKS = ["07-20220223.m4a", "08-20220325.m4a", "09-20230607.m4a", "10-20231121.m4a", "13-20231211.m4a"]

if __name__ == "__main__":
    made = []
    for i, (angle, hook, slides) in enumerate(CROYANCES, 1):
        name = f"kw-lot06-{angle}.mp4"
        video(hook, slides, os.path.join(OUT, name), track=os.path.join(MUSIC, TRACKS[i - 1]))
        made.append({"fichier": name, "angle": angle[:-1], "accroche": hook.replace("**", "")})
        print("ok", name, flush=True)
    for i, hook in enumerate(ANGLE_G["hooks"], 1):
        name = f"kw-lot06-{ANGLE_G['id']}-{i}.mp4"
        video(hook, ANGLE_G["slides"], os.path.join(OUT, name), track=os.path.join(MUSIC, TRACKS[i - 1]))
        made.append({"fichier": name, "angle": ANGLE_G["id"], "accroche": hook.replace("**", "")})
        print("ok", name, flush=True)
    json.dump(made, open(os.path.join(OUT, "lot06.json"), "w"), ensure_ascii=False, indent=1)
