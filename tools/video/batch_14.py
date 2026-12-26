"""Lot 14 du playbook Kwemou (phase 1) : angle « croyance » (K1 et K5, absentes du lot 13 ; K2, K3 et K4 avec de
nouvelles accroches ; K6 et K7 mises de côté, présentes aux lots 12 et 13) ;
+ angle « la diaspora partout dans le monde, pas seulement en Europe » (guide, section 2), testé au lot 4 seulement :
nouvelles diapositives et 5 nouvelles accroches, ancrées dans les voyages des fêtes.
Publiés les 28 et 29/12/2026 (TikTok en reels, Instagram en stories)."""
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
# K1 = le week-end au Futuroscope (validé le 02/12) ; K5 = les règles de confiance ; K2 = fonctionnement réel de Kwemou ;
# K3 et K4 s'arrêtent au temps 4 (preuve [À FOURNIR] ou scène non écrite).
CROYANCES = [
    ("croyance-K1j",
     "« Mes enfants ont déjà des copains à l’école. » Combien vivent, eux aussi, entre **deux cultures** ?",
     ["Des copains, oui. Rarement des copains qui vivent la même **double culture**.",
      "Un enfant a besoin des deux : ses copains de classe et des copains qui lui **ressemblent**.",
      "Ce qu’il ne vit qu’à la maison finit par lui paraître **bizarre** s’il ne le voit jamais ailleurs.",
      "Un week-end au Futuroscope, deux familles : des enfants qui ne voulaient plus **se quitter**."],
     "Un enfant a besoin des deux : ses copains de classe et des copains qui lui ressemblent. " + KW,
     "Vos enfants ont-ils un copain qui vit, lui aussi, entre deux cultures ?", "#DoubleCulture"),
    ("croyance-K5k",
     "« Je ne veux pas exposer mes enfants sur une appli. » Sur Kwemou, ce sont les **parents** qui sont membres.",
     ["Kwemou n’expose pas les **enfants**.",
      "Les enfants n’ont pas de compte, et aucune photo d’enfant n’est **publique**.",
      "Le lieu exact d’une rencontre n’est visible que par les familles **acceptées**.",
      "Aucune donnée n’est **vendue**."],
     "Ce sont les parents qui sont membres : les enfants n'ont pas de compte et aucune photo d'enfant n'est publique. " + KW,
     "Quelle règle compte le plus pour vous avant une rencontre ?", "#ConfianceParentale"),
    ("croyance-K2l",
     "« Je n’ai pas le temps d’organiser une sortie. » Alors n’organisez **rien**.",
     ["On n’a pas besoin d’organiser pour en **profiter**.",
      "On peut rejoindre la sortie d’une autre **famille**.",
      "Une famille propose, les autres viennent. Un parc ou un goûter **suffit**.",
      "Sur Kwemou, il suffit de dire « on **vient** »."],
     "Sur Kwemou, une famille propose une sortie et les autres viennent avec leurs enfants. " + KW,
     "Quelle sortie rejoindriez-vous la semaine prochaine ?", "#SortiesEnFamille"),
    ("croyance-K3l",
     "« Il n’y a pas d’autres familles africaines près de chez moi. » Ou elles ne savent pas que vous **existez** ?",
     ["On ne les voit pas parce que rien ne les **réunit**.",
      "Elles sont souvent à quelques rues, avec la même **envie**.",
      "On se croise aux mariages, aux deuils, aux tontines. Jamais avec les **enfants**."],
     "Elles sont souvent à quelques rues, avec la même envie. " + KW,
     "Dans votre ville, où croisez-vous d'autres familles africaines ?", "#VivreEnDiaspora"),
    ("croyance-K4l",
     "« Ils apprendront la langue plus tard. » Une langue se garde **maintenant**.",
     ["Plus tard, il n’y a souvent plus personne avec qui la **parler**.",
      "Une langue se garde en la parlant avec d’autres enfants, **maintenant**.",
      "Un enfant parle la langue de ses copains. Sans copain qui la parle, il répond en **français**."],
     "Une langue se garde en la parlant avec d'autres enfants, maintenant. " + KW,
     "Quelle langue de chez vous aimeriez-vous entendre vos enfants parler entre copains ?", "#LanguesAfricaines"),
]

ANGLE_E = {  # la diaspora partout dans le monde, pas seulement en Europe (testé au lot 4 seulement ; ici pendant les fêtes)
    "id": "E-monde",
    "slides": [
        "Des familles africaines vivent en Afrique, en Europe, en Amérique, en **Asie**.",
        "Partout, les enfants ont besoin de copains qui leur **ressemblent**.",
        "Sur Kwemou, une famille propose une sortie, dans sa ville ou là où elle **voyage**.",
        "Kwemou est ouvert à toutes les familles et à **tous les pays**.",
    ],
    "hooks": [
        "Paris, Abidjan, Montréal : partout, nos enfants cherchent des copains qui leur **ressemblent**.",
        "En voyage pour les fêtes ? Vos enfants peuvent se faire des copains **là-bas aussi**.",
        "Nos enfants grandissent sur plusieurs continents. Le lien, lui, peut **voyager**.",
        "En Afrique ou ailleurs, les familles ont le même besoin : **se retrouver**.",
        "Nouvelle ville, nouvelle école : qui seront les premiers copains de vos **enfants** ?",
    ],
    "body": "Kwemou est ouvert à toutes les familles africaines, en Afrique et dans la diaspora. " + KW,
    "question": "Dans quelle ville vos enfants grandissent-ils ?",
    "tag": "#FamillesDuMonde",
}

TRACKS = ["05-20210321.m4a", "06-20210503.m4a", "07-20220223.m4a", "08-20220325.m4a", "09-20230607.m4a"]


def caption(hook, body, question, tag, src):
    return f"{hook}\n\n{body}\n\n{question} 🌱\n\nkwemou.com/rejoindre?src={src}\n\n{TAGS} {tag}"


if __name__ == "__main__":
    made = []
    for i, (angle, hook, slides, body, q, tag) in enumerate(CROYANCES, 1):
        name = f"kw-lot14-{angle}.mp4"
        video(hook, slides, os.path.join(OUT, name), track=os.path.join(MUSIC, TRACKS[i - 1]))
        h = hook.replace("**", "")
        made.append({"fichier": name, "cle": f"lot14-{angle}", "angle": angle[:-1], "accroche": h,
                     "tiktok": caption(h, body, q, tag, "tiktok"), "instagram": caption(h, body, q, tag, "instagram")})
        print("ok", name, flush=True)
    for i, hook in enumerate(ANGLE_E["hooks"], 1):
        name = f"kw-lot14-{ANGLE_E['id']}-{i}.mp4"
        video(hook, ANGLE_E["slides"], os.path.join(OUT, name), track=os.path.join(MUSIC, TRACKS[i - 1]))
        h = hook.replace("**", "")
        made.append({"fichier": name, "cle": f"lot14-{ANGLE_E['id']}-{i}", "angle": ANGLE_E["id"], "accroche": h,
                     "tiktok": caption(h, ANGLE_E["body"], ANGLE_E["question"], ANGLE_E["tag"], "tiktok"),
                     "instagram": caption(h, ANGLE_E["body"], ANGLE_E["question"], ANGLE_E["tag"], "instagram")})
        print("ok", name, flush=True)
    json.dump(made, open(os.path.join(OUT, "lot14.json"), "w"), ensure_ascii=False, indent=1)
