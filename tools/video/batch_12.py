"""Lot 12 du playbook Kwemou (phase 1) : angle « croyance » (K6, la moins testée ; K1, absente du lot 11 ; K7, K5 et K4
avec de nouvelles accroches ; K2 et K3 mises de côté, présentes aux lots 10 et 11) ;
+ angle « la solitude des familles de la diaspora, et celle des pères » (guide, section 2). Tous les angles de la section 2
ont déjà été testés : on reprend un des moins testés (une seule série, lot 2), mêmes diapositives, 5 nouvelles accroches.
Publiés les 24 et 25/12/2026 (TikTok en reels, Instagram en stories)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from kwemou_video import video

ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
MUSIC = os.environ.get("KW_MUSIC", os.path.join(ROOT, "..", "streetsweeper-cards", "tools", "tiktok", "music"))
OUT = os.path.join(ROOT, "videos", "2026-12")
os.makedirs(OUT, exist_ok=True)

TAGS = "#Kwemou #FamillesAfricaines #DiasporaAfricaine"
KW = "Kwemou réunit des familles africaines pour que nos enfants grandissent ensemble."

# Méthode en 5 temps. Preuve seulement quand elle est réelle et écrite dans la banque :
# K1 = le week-end au Futuroscope (validé le 02/12) ; K5 = les règles de confiance ; K6 = fonctionnement réel de Kwemou ;
# K4 et K7 s'arrêtent au temps 4 (preuve non écrite ou [À FOURNIR]).
CROYANCES = [
    ("croyance-K6i",
     "« Encore une appli de plus sur le téléphone. » Celle-ci sert à vous donner **rendez-vous**.",
     ["Kwemou n’est pas un réseau **social**.",
      "C’est une appli qu’on ferme pour aller **dehors**.",
      "Ni fil, ni likes : elle sert à se donner **rendez-vous**.",
      "Ensuite, tout se passe au parc, au goûter, au **musée**."],
     "Kwemou n'est pas un réseau social : c'est une appli qu'on ferme pour aller dehors. " + KW,
     "Quelle sortie aimeriez-vous faire ce mois-ci, loin des écrans ?", "#MoinsDEcrans"),
    ("croyance-K1i",
     "« Mes enfants ont déjà des copains à l’école. » Et un copain qui les comprend sans **traduire** ?",
     ["Des copains, oui. Rarement des copains qui vivent la même **double culture**.",
      "Un enfant a besoin des deux : ses copains de classe et des copains qui lui **ressemblent**.",
      "Ce qu’il ne vit qu’à la maison, la langue, la cuisine, les fêtes, finit par lui paraître **bizarre**.",
      "Un week-end au Futuroscope, deux familles : des enfants qui ne voulaient plus **se quitter**."],
     "Un enfant a besoin des deux : ses copains de classe et des copains qui lui ressemblent. " + KW,
     "Vos enfants ont-ils un copain qui leur ressemble ?", "#DoubleCulture"),
    ("croyance-K7i",
     "« Les autres familles ne sont pas comme nous. » Au parc, les enfants ne se posent pas la **question**.",
     ["On juge souvent sans s’être jamais **vus**.",
      "Les enfants, eux, ne font pas le **tri**.",
      "L’amitié des enfants entraîne celle des **parents**."],
     "Les enfants ne font pas le tri, et leur amitié entraîne celle des parents. " + KW,
     "Qu'est-ce qui vous retient de rencontrer d'autres familles ?", "#Parentalité"),
    ("croyance-K5j",
     "Vous hésitez à rejoindre d’autres familles par peur d’exposer vos **enfants** ?",
     ["Kwemou n’expose pas les **enfants**.",
      "Ce sont les parents qui sont **membres**.",
      "Les enfants n’ont pas de compte, et aucune photo d’enfant n’est **publique**.",
      "Le lieu exact n’est visible que par les familles acceptées. Aucune donnée n’est **vendue**."],
     "Ce sont les parents qui sont membres : les enfants n'ont pas de compte et aucune photo d'enfant n'est publique. " + KW,
     "Quelle règle compte le plus pour vous avant une rencontre ?", "#ConfianceParentale"),
    ("croyance-K4j",
     "« Ils apprendront la langue plus tard. » Et s’ils n’ont personne avec qui la **parler** ?",
     ["Plus tard, il n’y a souvent plus personne avec qui la **parler**.",
      "Une langue se garde en la parlant avec d’autres enfants, **maintenant**.",
      "Un enfant parle la langue de ses copains. Sans copain qui la parle, il répond en **français**."],
     "Une langue se garde en la parlant avec d'autres enfants, maintenant. " + KW,
     "Quelle langue de chez vous aimeriez-vous entendre vos enfants parler entre copains ?", "#LanguesAfricaines"),
]

ANGLE_C = {  # la solitude des familles de la diaspora, et celle des pères (mêmes diapositives que le lot 2)
    "id": "C-solitude",
    "slides": [
        "Loin de chez nous, on a laissé la **cour** : les cousins, les tantes, les voisins qui passaient.",
        "Ici, on travaille, on rentre, et le week-end se passe **entre soi**.",
        "Sur Kwemou, une famille propose une **sortie**. D’autres familles viennent avec leurs enfants.",
        "Pendant que les enfants jouent, les parents **se parlent**. Et se revoient.",
    ],
    "hooks": [
        "Le samedi, vos enfants jouent avec qui, à part leurs **frères et sœurs** ?",
        "Des collègues toute la semaine. Et personne à appeler le **samedi**.",
        "Là-bas, les enfants grandissaient dans une cour pleine. Ici, dans un salon **calme**.",
        "Quand la famille est loin, qui devient la famille de vos **enfants** ?",
        "Ici, combien de familles pourriez-vous appeler pour un goûter **samedi** ?",
    ],
    "body": "Sur Kwemou, une famille propose une sortie et d'autres familles viennent avec leurs enfants. " + KW,
    "question": "Avec quelle famille aimeriez-vous passer votre prochain samedi ?",
    "tag": "#VivreEnDiaspora",
}

TRACKS = ["10-20231121.m4a", "11-20231122.m4a", "12-20231124.m4a", "13-20231211.m4a", "15-20231230.m4a"]


def caption(hook, body, question, tag, src):
    return f"{hook}\n\n{body}\n\n{question} 🌱\n\nkwemou.com/rejoindre?src={src}\n\n{TAGS} {tag}"


if __name__ == "__main__":
    made = []
    for i, (angle, hook, slides, body, q, tag) in enumerate(CROYANCES, 1):
        name = f"kw-lot12-{angle}.mp4"
        video(hook, slides, os.path.join(OUT, name), track=os.path.join(MUSIC, TRACKS[i - 1]))
        h = hook.replace("**", "")
        made.append({"fichier": name, "cle": f"lot12-{angle}", "angle": angle[:-1], "accroche": h,
                     "tiktok": caption(h, body, q, tag, "tiktok"), "instagram": caption(h, body, q, tag, "instagram")})
        print("ok", name, flush=True)
    for i, hook in enumerate(ANGLE_C["hooks"], 1):
        name = f"kw-lot12-{ANGLE_C['id']}-{i}.mp4"
        video(hook, ANGLE_C["slides"], os.path.join(OUT, name), track=os.path.join(MUSIC, TRACKS[i - 1]))
        h = hook.replace("**", "")
        made.append({"fichier": name, "cle": f"lot12-{ANGLE_C['id']}-{i}", "angle": ANGLE_C["id"], "accroche": h,
                     "tiktok": caption(h, ANGLE_C["body"], ANGLE_C["question"], ANGLE_C["tag"], "tiktok"),
                     "instagram": caption(h, ANGLE_C["body"], ANGLE_C["question"], ANGLE_C["tag"], "instagram")})
        print("ok", name, flush=True)
    json.dump(made, open(os.path.join(OUT, "lot12.json"), "w"), ensure_ascii=False, indent=1)
