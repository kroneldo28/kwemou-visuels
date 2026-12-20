"""Lot 11 du playbook Kwemou (phase 1) : angle « croyance » (K7 et K5, absentes du lot 10 ; K4, la moins mesurée
après K7 ; K3 et K2 avec de nouvelles accroches ; K1 et K6 laissées de côté, présentes au lot 10) ;
+ angle « la confiance, condition avant tout pour des parents » (guide, section 2). Tous les angles de la section 2
ont déjà été testés : on reprend celui qui a la deuxième meilleure moyenne de vues TikTok (lot 7, 233 vues en moyenne
au 19/12 ; l'Effet Miroir, premier, vient de passer au lot 10), mêmes diapositives, 5 nouvelles accroches.
Publiés les 22 et 23/12/2026 (TikTok en reels, Instagram en stories)."""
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
# K2 = fonctionnement réel de Kwemou ; K5 = les règles de confiance ;
# K3, K4 et K7 s'arrêtent au temps 4 (preuve [À FOURNIR] ou scène vécue non écrite).
CROYANCES = [
    ("croyance-K7h",
     "« Les autres familles ne sont pas comme nous. » Qui a dit ça, les parents ou les **enfants** ?",
     ["On juge souvent sans s’être jamais **vus**.",
      "Les enfants, eux, ne font pas le **tri**.",
      "Leur amitié entraîne celle des **parents**."],
     "Les enfants ne font pas le tri, et leur amitié entraîne celle des parents. " + KW,
     "Qu'est-ce qui vous retient de rencontrer d'autres familles ?", "#Parentalité"),
    ("croyance-K5i",
     "« Je ne veux pas exposer mes enfants sur une appli. » Sur Kwemou, ils n’ont même pas de **compte**.",
     ["Kwemou n’expose pas les **enfants**.",
      "Ce sont les parents qui sont **membres**.",
      "Les enfants n’ont pas de compte, et aucune photo d’enfant n’est **publique**.",
      "Le lieu exact n’est visible que par les familles acceptées. Aucune donnée n’est **vendue**."],
     "Ce sont les parents qui sont membres : les enfants n'ont pas de compte et aucune photo d'enfant n'est publique. " + KW,
     "Quelle règle compte le plus pour vous avant une rencontre ?", "#ConfianceParentale"),
    ("croyance-K4i",
     "« Ils apprendront la langue plus tard. » Avec quels copains, **plus tard** ?",
     ["Plus tard, il n’y a souvent plus personne avec qui la **parler**.",
      "Une langue se garde en la parlant avec d’autres enfants, **maintenant**.",
      "Un enfant parle la langue de ses copains. Sans copain qui la parle, il répond en **français**."],
     "Une langue se garde en la parlant avec d'autres enfants, maintenant. " + KW,
     "Quelle langue de chez vous aimeriez-vous entendre vos enfants parler entre copains ?", "#LanguesAfricaines"),
    ("croyance-K3j",
     "« Il n’y a pas d’autres familles africaines près de chez moi. » Vous les croisez peut-être déjà aux **tontines**.",
     ["On ne les voit pas, parce que rien ne les **réunit**.",
      "Elles sont souvent à quelques rues, avec la même **envie**.",
      "On se croise aux mariages, aux deuils, aux tontines. Jamais avec les **enfants**."],
     "Elles sont souvent à quelques rues, avec la même envie. " + KW,
     "Où croisez-vous les autres familles africaines de votre ville ?", "#VivreEnDiaspora"),
    ("croyance-K2j",
     "« Je n’ai pas le temps d’organiser une sortie. » Bonne nouvelle : vous n’avez pas à **organiser**.",
     ["On n’a pas besoin d’organiser pour en **profiter**.",
      "On peut rejoindre la sortie d’une autre **famille**.",
      "Une famille propose, les autres viennent. Un parc ou un goûter **suffit**.",
      "Sur Kwemou, il suffit de dire « on **vient** »."],
     "Une famille propose une sortie, les autres viennent avec leurs enfants. " + KW,
     "Quelle sortie rejoindriez-vous ce mois-ci ?", "#SortiesEnFamille"),
]

ANGLE_H = {  # la confiance, condition avant tout pour des parents (mêmes diapositives que le lot 7)
    "id": "H-confiance",
    "slides": [
        "Sur Kwemou, les enfants n’ont pas de **compte**.",
        "Aucune photo d’enfant n’est **publique**.",
        "Le lieu exact n’est visible que par les familles **acceptées**.",
        "Aucune donnée n’est **vendue**.",
    ],
    "hooks": [
        "Vous laisseriez l’adresse de votre sortie en famille à n’importe **qui** ?",
        "Avant le parc, avant le goûter : la **confiance**.",
        "Une appli pour des familles, sans aucune photo d’enfant **publique**.",
        "Ce que nous ne demandons jamais aux enfants : un **compte**.",
        "Pour sortir avec d’autres familles, il faut d’abord savoir qui **vient**.",
    ],
    "body": "Les enfants n'ont pas de compte, aucune photo d'enfant n'est publique, le lieu exact n'est visible que par les familles acceptées et aucune donnée n'est vendue. " + KW,
    "question": "Quelle règle compte le plus pour vous avant une rencontre ?",
    "tag": "#ConfianceParentale",
}

TRACKS = ["06-20210503.m4a", "07-20220223.m4a", "08-20220325.m4a", "09-20230607.m4a", "14-20231225.m4a"]


def caption(hook, body, question, tag, src):
    return f"{hook}\n\n{body}\n\n{question} 🌱\n\nkwemou.com/rejoindre?src={src}\n\n{TAGS} {tag}"


if __name__ == "__main__":
    made = []
    for i, (angle, hook, slides, body, q, tag) in enumerate(CROYANCES, 1):
        name = f"kw-lot11-{angle}.mp4"
        video(hook, slides, os.path.join(OUT, name), track=os.path.join(MUSIC, TRACKS[i - 1]))
        h = hook.replace("**", "")
        made.append({"fichier": name, "cle": f"lot11-{angle}", "angle": angle[:-1], "accroche": h,
                     "tiktok": caption(h, body, q, tag, "tiktok"), "instagram": caption(h, body, q, tag, "instagram")})
        print("ok", name, flush=True)
    for i, hook in enumerate(ANGLE_H["hooks"], 1):
        name = f"kw-lot11-{ANGLE_H['id']}-{i}.mp4"
        video(hook, ANGLE_H["slides"], os.path.join(OUT, name), track=os.path.join(MUSIC, TRACKS[i - 1]))
        h = hook.replace("**", "")
        made.append({"fichier": name, "cle": f"lot11-{ANGLE_H['id']}-{i}", "angle": ANGLE_H["id"], "accroche": h,
                     "tiktok": caption(h, ANGLE_H["body"], ANGLE_H["question"], ANGLE_H["tag"], "tiktok"),
                     "instagram": caption(h, ANGLE_H["body"], ANGLE_H["question"], ANGLE_H["tag"], "instagram")})
        print("ok", name, flush=True)
    json.dump(made, open(os.path.join(OUT, "lot11.json"), "w"), ensure_ascii=False, indent=1)
