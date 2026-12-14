"""Lot 8 du playbook Kwemou (phase 1) : angle « croyance » (K4 et K5, absentes du lot 7 ; K2, K3 et K6, parmi
les moins testées ; K1 et K7, testées 5 fois, laissées de côté) ; + angle « l'enfant qui a besoin de se voir
chez les autres (l'Effet Miroir) » (guide, section 2). Tous les angles de la section 2 ont déjà été testés une
fois : on reprend celui testé il y a le plus longtemps (lot 1, « copains »), avec 5 nouvelles accroches.
Publiés les 16 et 17/12/2026 (TikTok en reels, Instagram en stories)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kwemou_video import video

MUSIC = "/home/claude/streetsweeper-cards/tools/tiktok/music"
OUT = "/home/claude/kwemou-visuels/videos/2026-12"
os.makedirs(OUT, exist_ok=True)

TAGS = "#Kwemou #FamillesAfricaines #DiasporaAfricaine"
KW = "Kwemou réunit des familles africaines pour que nos enfants grandissent ensemble."

# Méthode en 5 temps. Preuve seulement quand elle est réelle et écrite dans la banque :
# K2 et K6 = fonctionnement réel de Kwemou ; K5 = règles de confiance ;
# K3 et K4 s'arrêtent au temps 4 (preuve [À FOURNIR] ou « scène vécue par Ronel » non écrite).
CROYANCES = [
    ("croyance-K4g",
     "Plus tard, avec qui vos enfants parleront-ils votre **langue** ?",
     ["Plus tard, il n’y a souvent plus personne avec qui la **parler**.",
      "Une langue se garde en la parlant avec d’autres enfants, **maintenant**.",
      "Un enfant parle la langue de ses copains. Sans copain qui la parle, il répond en **français**."],
     "Une langue se garde en la parlant avec d'autres enfants, maintenant. " + KW,
     "Quelle langue aimeriez-vous entendre vos enfants parler entre copains ?", "#LanguesAfricaines"),
    ("croyance-K5g",
     "Rencontrer d’autres familles sur une appli, c’est exposer vos **enfants** ?",
     ["Kwemou n’expose pas les **enfants**.",
      "Ce sont les parents qui sont **membres**.",
      "Les enfants n’ont pas de compte et aucune photo d’enfant n’est **publique**.",
      "Le lieu exact n’est visible que par les familles acceptées, et aucune donnée n’est **vendue**."],
     "Ce sont les parents qui sont membres : les enfants n'ont pas de compte et aucune photo d'enfant n'est publique. " + KW,
     "Quelle règle compte le plus pour vous avant une rencontre ?", "#ConfianceParentale"),
    ("croyance-K2g",
     "Pas le temps d’organiser une sortie ? Rejoignez celle d’une autre **famille**.",
     ["On n’a pas besoin d’organiser pour en **profiter**.",
      "Une famille propose une sortie, les autres **viennent**.",
      "Un parc ou un goûter **suffit**.",
      "Sur Kwemou, il suffit de dire « on **vient** »."],
     "Une famille propose, les autres viennent avec leurs enfants. " + KW,
     "Quelle sortie rejoindriez-vous ce mois-ci ?", "#SortiesEnFamille"),
    ("croyance-K3g",
     "« Il n’y a pas d’autres familles africaines près de chez moi. » Vous en êtes **sûr** ?",
     ["On ne les voit pas, parce que rien ne les **réunit**.",
      "Elles sont souvent à quelques rues, avec la même **envie**.",
      "On se croise aux mariages, aux deuils, aux tontines. Rarement avec les **enfants**."],
     "Elles sont souvent à quelques rues, avec la même envie. " + KW,
     "Dans quelle ville vivez-vous ?", "#VivreEnDiaspora"),
    ("croyance-K6g",
     "« Encore une appli de plus. » Oui, mais une appli qu’on **ferme**.",
     ["Kwemou n’est pas un réseau **social**.",
      "Sans fil ni likes, elle sert à se donner **rendez-vous**.",
      "Ensuite, tout se passe **dehors**."],
     "L'appli sert à se donner rendez-vous, puis tout se passe dehors. " + KW,
     "Quand vos enfants ont-ils joué dehors avec des copains pour la dernière fois ?", "#MoinsDEcrans"),
]

ANGLE_A = {  # l'enfant qui a besoin de se voir chez les autres (l'Effet Miroir)
    "id": "A-miroir",
    "slides": [
        "Un enfant a besoin de se voir chez les **autres**.",
        "Sinon, ce qu’il ne vit qu’à la maison finit par lui paraître **bizarre**.",
        "Avec d’autres familles africaines, la langue, la cuisine et les fêtes deviennent **normales**.",
    ],
    "hooks": [
        "Votre enfant voit-il, ailleurs qu’à la maison, des enfants qui lui **ressemblent** ?",
        "Un enfant ne se construit pas seulement avec des copains. Il se construit avec des **miroirs**.",
        "La langue, la cuisine, les fêtes de la maison : votre enfant les voit-il **ailleurs** ?",
        "Deux familles. Un parc. Et votre enfant se voit enfin chez les **autres**.",
        "À l’école, votre enfant est peut-être le seul à vivre deux cultures. Il n’a pas à l’être **partout**.",
    ],
    "body": "Un enfant a besoin de se voir chez les autres. " + KW,
    "question": "Où vos enfants voient-ils des enfants qui leur ressemblent ?",
    "tag": "#DoubleCulture",
}

TRACKS = ["18-20240125.m4a", "19-20240126.m4a", "13-20231211.m4a", "16-20231231.m4a", "10-20231121.m4a"]


def caption(hook, body, question, tag, src):
    return f"{hook}\n\n{body}\n\n{question} 🌱\n\nkwemou.com/rejoindre?src={src}\n\n{TAGS} {tag}"


if __name__ == "__main__":
    made = []
    for i, (angle, hook, slides, body, q, tag) in enumerate(CROYANCES, 1):
        name = f"kw-lot08-{angle}.mp4"
        video(hook, slides, os.path.join(OUT, name), track=os.path.join(MUSIC, TRACKS[i - 1]))
        h = hook.replace("**", "")
        made.append({"fichier": name, "cle": f"lot08-{angle}", "angle": angle[:-1], "accroche": h,
                     "tiktok": caption(h, body, q, tag, "tiktok"), "instagram": caption(h, body, q, tag, "instagram")})
        print("ok", name, flush=True)
    for i, hook in enumerate(ANGLE_A["hooks"], 1):
        name = f"kw-lot08-{ANGLE_A['id']}-{i}.mp4"
        video(hook, ANGLE_A["slides"], os.path.join(OUT, name), track=os.path.join(MUSIC, TRACKS[i - 1]))
        h = hook.replace("**", "")
        made.append({"fichier": name, "cle": f"lot08-{ANGLE_A['id']}-{i}", "angle": ANGLE_A["id"], "accroche": h,
                     "tiktok": caption(h, ANGLE_A["body"], ANGLE_A["question"], ANGLE_A["tag"], "tiktok"),
                     "instagram": caption(h, ANGLE_A["body"], ANGLE_A["question"], ANGLE_A["tag"], "instagram")})
        print("ok", name, flush=True)
    json.dump(made, open(os.path.join(OUT, "lot08.json"), "w"), ensure_ascii=False, indent=1)
