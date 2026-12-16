"""Lot 9 du playbook Kwemou (phase 1) : angle « croyance » (K1 et K7, absentes du lot 8 ; K5, absente du lot 7 ;
K2 et K3, les plus anciennes du lot 8 ; K4 laissée de côté car l'autre angle parle déjà de la langue) ;
+ angle « la langue et la culture qui se perdent en une génération » (guide, section 2). Tous les angles de la
section 2 ont déjà été testés : on reprend le plus ancien (lot 1, dont 3 vidéos sur 5 n'avaient fait que 1 ou 2 vues),
avec 5 nouvelles accroches.
Publiés les 18 et 19/12/2026 (TikTok en reels, Instagram en stories)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kwemou_video import video

MUSIC = "/home/claude/streetsweeper-cards/tools/tiktok/music"
OUT = "/home/claude/kwemou-visuels/videos/2026-12"
os.makedirs(OUT, exist_ok=True)

TAGS = "#Kwemou #FamillesAfricaines #DiasporaAfricaine"
KW = "Kwemou réunit des familles africaines pour que nos enfants grandissent ensemble."

# Méthode en 5 temps. Preuve seulement quand elle est réelle et écrite dans la banque :
# K1 = week-end au Futuroscope (validé le 02/12) ; K2 = fonctionnement réel ; K5 = règles de confiance ;
# K3 et K7 s'arrêtent au temps 4 (preuve [À FOURNIR]).
CROYANCES = [
    ("croyance-K1g",
     "« Mes enfants ont déjà des copains à l’école. » Et des copains qui mangent comme eux le **dimanche** ?",
     ["Des copains, oui. Rarement des copains qui vivent la même double **culture**.",
      "Un enfant a besoin des deux : ses copains de classe, et des copains qui lui **ressemblent**.",
      "Ce qu’il ne vit qu’à la maison finit par lui paraître bizarre, s’il ne le voit jamais **ailleurs**.",
      "En avril, deux familles ont passé un week-end au Futuroscope. Les enfants ne voulaient plus se **quitter**."],
     "Un enfant a besoin de ses copains de classe, et de copains qui vivent la même double culture. " + KW,
     "Vos enfants ont-ils un copain qui leur ressemble ?", "#DoubleCulture"),
    ("croyance-K7g",
     "« Les autres familles ne sont pas comme nous. » Vos enfants s’en **moquent**.",
     ["On juge souvent sans s’être jamais **vus**.",
      "Les enfants, eux, ne font pas le **tri**.",
      "Ils jouent. Et leur amitié entraîne celle des **parents**."],
     "Les enfants ne font pas le tri, et leur amitié entraîne celle des parents. " + KW,
     "Avec quelle famille vos enfants aimeraient-ils jouer ?", "#Parentalité"),
    ("croyance-K5h",
     "« Je ne veux pas exposer mes enfants sur une appli. » Voici nos 4 **règles**.",
     ["Kwemou n’expose pas les enfants. Ce sont les parents qui sont **membres**.",
      "Règles 1 et 2 : les enfants n’ont pas de compte, et aucune photo d’enfant n’est **publique**.",
      "Règle 3 : le lieu exact n’est visible que par les familles **acceptées**.",
      "Règle 4 : aucune donnée n’est **vendue**."],
     "Ce sont les parents qui sont membres : les enfants n'ont pas de compte et aucune photo d'enfant n'est publique. " + KW,
     "Quelle règle compte le plus pour vous avant une rencontre ?", "#ConfianceParentale"),
    ("croyance-K2h",
     "Vous croyez qu’il faut tout organiser pour sortir entre familles ? Il suffit de **venir**.",
     ["On n’a pas besoin d’organiser pour en **profiter**.",
      "Vous pouvez rejoindre la sortie d’une autre **famille**.",
      "Une famille propose, les autres viennent. Un parc ou un goûter **suffit**."],
     "Une famille propose une sortie, les autres viennent avec leurs enfants. " + KW,
     "Quelle sortie rejoindriez-vous ce mois-ci ?", "#SortiesEnFamille"),
    ("croyance-K3h",
     "Combien de familles africaines dans votre quartier ? Peut-être plus que vous ne **croyez**.",
     ["On ne les voit pas, parce que rien ne les **réunit**.",
      "Elles sont souvent à quelques rues, avec la même **envie**.",
      "On se croise aux mariages, aux deuils, aux tontines. Rarement avec les **enfants**."],
     "Elles sont souvent à quelques rues, avec la même envie. " + KW,
     "Dans quelle ville vivez-vous ?", "#VivreEnDiaspora"),
]

ANGLE_A = {  # la langue et la culture qui se perdent en une génération
    "id": "B-langue",
    "slides": [
        "Un enfant parle la langue de ses **copains**.",
        "Si aucun ne parle la vôtre, il vous répond en **français**.",
        "Une langue se garde en jouant, en riant, en se disputant avec d’autres **enfants**.",
        "Dans votre ville, d’autres familles la parlent peut-être **aussi**.",
    ],
    "hooks": [
        "Vos enfants comprennent votre langue. Avec qui la **parlent-ils** ?",
        "Une langue qu’un enfant n’entend que de ses parents finit par se **taire**.",
        "Au téléphone avec les grands-parents, qui fait **l’interprète** ?",
        "Pour garder une langue, un enfant a besoin de copains qui la **parlent**.",
        "Wolof, lingala, swahili, éwondo : quelle langue parle-t-on chez **vous** ?",
    ],
    "body": "Un enfant parle la langue de ses copains. " + KW,
    "question": "Quelle langue aimeriez-vous que vos enfants parlent entre copains ?",
    "tag": "#LanguesAfricaines",
}

TRACKS = ["10-20231121.m4a", "16-20231231.m4a", "18-20240125.m4a", "13-20231211.m4a", "19-20240126.m4a"]


def caption(hook, body, question, tag, src):
    return f"{hook}\n\n{body}\n\n{question} 🌱\n\nkwemou.com/rejoindre?src={src}\n\n{TAGS} {tag}"


if __name__ == "__main__":
    made = []
    for i, (angle, hook, slides, body, q, tag) in enumerate(CROYANCES, 1):
        name = f"kw-lot09-{angle}.mp4"
        video(hook, slides, os.path.join(OUT, name), track=os.path.join(MUSIC, TRACKS[i - 1]))
        h = hook.replace("**", "")
        made.append({"fichier": name, "cle": f"lot09-{angle}", "angle": angle[:-1], "accroche": h,
                     "tiktok": caption(h, body, q, tag, "tiktok"), "instagram": caption(h, body, q, tag, "instagram")})
        print("ok", name, flush=True)
    for i, hook in enumerate(ANGLE_A["hooks"], 1):
        name = f"kw-lot09-{ANGLE_A['id']}-{i}.mp4"
        video(hook, ANGLE_A["slides"], os.path.join(OUT, name), track=os.path.join(MUSIC, TRACKS[i - 1]))
        h = hook.replace("**", "")
        made.append({"fichier": name, "cle": f"lot09-{ANGLE_A['id']}-{i}", "angle": ANGLE_A["id"], "accroche": h,
                     "tiktok": caption(h, ANGLE_A["body"], ANGLE_A["question"], ANGLE_A["tag"], "tiktok"),
                     "instagram": caption(h, ANGLE_A["body"], ANGLE_A["question"], ANGLE_A["tag"], "instagram")})
        print("ok", name, flush=True)
    json.dump(made, open(os.path.join(OUT, "lot09.json"), "w"), ensure_ascii=False, indent=1)
