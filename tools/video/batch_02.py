"""Lot 2 du playbook Kwemou (phase 1) : angle « croyance » (K1, K2, K3, K5, K6) + angle « solitude », publiés les 04 et 05/12/2026."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kwemou_video import video

MUSIC = "/home/claude/streetsweeper-cards/tools/tiktok/music"
OUT = "/home/claude/kwemou-visuels/videos/2026-12"
os.makedirs(OUT, exist_ok=True)

# Angle « croyance » : méthode en 5 temps, une croyance par vidéo (banque, section 2).
# Preuve seulement quand elle est réelle et écrite dans la banque ; K3 s'arrête au temps 4.
CROYANCES = [
    ("croyance-K1",
     "« Mes enfants ont déjà des **copains** à l’école. »",
     ["Des copains, oui. Rarement des copains qui vivent la même **double culture**.",
      "Un enfant a besoin des deux : ses copains de classe et des copains qui lui **ressemblent**.",
      "Sinon, ce qu’il ne vit qu’à la maison, la langue, la cuisine, les fêtes, finit par lui paraître **bizarre**.",
      "Un week-end au Futuroscope, deux familles : des enfants qui ne voulaient plus **se quitter**."]),
    ("croyance-K2",
     "« Je n’ai pas le temps d’organiser une **sortie**. »",
     ["Vous n’avez pas besoin d’organiser pour en **profiter**.",
      "Vous pouvez rejoindre la sortie d’une **autre famille**.",
      "Une famille propose, les autres viennent. Un parc ou un goûter **suffit**."]),
    ("croyance-K3",
     "« Il n’y a pas d’autres familles africaines **près de chez moi**. »",
     ["On ne les voit pas parce que rien ne les **réunit**.",
      "Elles sont souvent à quelques rues, avec la **même envie**.",
      "On se croise aux mariages, aux deuils, aux tontines. Jamais avec les **enfants**."]),
    ("croyance-K5",
     "« Je ne veux pas exposer mes enfants sur une **appli**. »",
     ["Kwemou n’expose pas les **enfants**. Ce sont les **parents** qui sont membres.",
      "Les enfants n’ont pas de compte. Aucune photo d’enfant n’est **publique**.",
      "Le lieu exact n’est visible que par les familles acceptées. Aucune donnée n’est **vendue**."]),
    ("croyance-K6",
     "« Encore une appli de plus sur le **téléphone**. »",
     ["Kwemou n’est pas fait pour **défiler**.",
      "C’est une appli qu’on **ferme** pour aller dehors.",
      "Ni fil ni likes : elle sert à se donner **rendez-vous**."]),
]

ANGLE_C = {  # la solitude des familles de la diaspora, et celle des pères
    "id": "C-solitude",
    "slides": [
        "Loin de chez nous, on a laissé la **cour** : les cousins, les tantes, les voisins qui passaient.",
        "Ici, on travaille, on rentre, et le week-end se passe **entre soi**.",
        "Sur Kwemou, une famille propose une **sortie**. D’autres familles viennent avec leurs enfants.",
        "Pendant que les enfants jouent, les parents **se parlent**. Et se revoient.",
    ],
    "hooks": [
        "Quand avez-vous passé un samedi avec **une autre famille** pour la dernière fois ?",
        "Loin de chez nous, la famille a rétréci. Elle tient dans **un appartement**.",
        "Papa, qui sont vos **amis** ici ?",
        "On a quitté une cour pleine de cousins pour des week-ends **à quatre**.",
        "La solitude d’un parent ne se voit pas. Sauf dans son **agenda du samedi**.",
    ],
}

TRACKS = ["09-20230607.m4a", "08-20220325.m4a", "07-20220223.m4a", "04-20190318.m4a", "10-20231121.m4a"]

if __name__ == "__main__":
    made = []
    for i, (angle, hook, slides) in enumerate(CROYANCES, 1):
        name = f"kw-lot02-{angle}.mp4"
        video(hook, slides, os.path.join(OUT, name), track=os.path.join(MUSIC, TRACKS[i - 1]))
        made.append({"fichier": name, "angle": angle, "accroche": hook.replace("**", "")})
        print("ok", name, flush=True)
    for i, hook in enumerate(ANGLE_C["hooks"], 1):
        name = f"kw-lot02-{ANGLE_C['id']}-{i}.mp4"
        video(hook, ANGLE_C["slides"], os.path.join(OUT, name), track=os.path.join(MUSIC, TRACKS[i - 1]))
        made.append({"fichier": name, "angle": ANGLE_C["id"], "accroche": hook.replace("**", "")})
        print("ok", name, flush=True)
    json.dump(made, open(os.path.join(OUT, "lot02.json"), "w"), ensure_ascii=False, indent=1)
