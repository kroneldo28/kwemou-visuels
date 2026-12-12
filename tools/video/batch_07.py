"""Lot 7 du playbook Kwemou (phase 1) : angle « croyance » (K2 et K3, absentes du lot 6 et parmi les moins
testées ; K6 la moins testée ; K1 avec sa preuve réelle ; K7) ; + angle « la confiance, condition avant tout
pour des parents » (guide, section 2, jamais testé comme angle). Publiés les 14 et 15/12/2026
(TikTok en reels, Instagram en stories)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kwemou_video import video

MUSIC = "/home/claude/streetsweeper-cards/tools/tiktok/music"
OUT = "/home/claude/kwemou-visuels/videos/2026-12"
os.makedirs(OUT, exist_ok=True)

TAGS = "#Kwemou #FamillesAfricaines #DiasporaAfricaine"
KW = "Kwemou réunit des familles africaines pour que nos enfants grandissent ensemble."

# Méthode en 5 temps. Preuve seulement quand elle est réelle et écrite dans la banque :
# K1 = week-end au Futuroscope (discours indirect) ; K2 et K6 = fonctionnement réel de Kwemou (dit aux temps 2 à 4) ;
# K3 et K7 s'arrêtent au temps 4 (preuve [À FOURNIR]).
CROYANCES = [
    ("croyance-K2f",
     "« Je n’ai pas le temps d’organiser une sortie. » Il suffit de dire « on **vient** ».",
     ["On n’a pas besoin d’organiser pour en **profiter**.",
      "Sur Kwemou, une famille propose une sortie. Les autres **viennent**.",
      "Un parc ou un goûter **suffit**."],
     "Une famille propose, les autres viennent avec leurs enfants. " + KW,
     "Quelle sortie rejoindriez-vous ce mois-ci ?", "#SortiesEnFamille"),
    ("croyance-K3f",
     "Aucune famille africaine près de chez vous ? Ou aucune **occasion** de vous voir ?",
     ["On ne les voit pas, parce que rien ne les **réunit**.",
      "On se croise aux mariages, aux deuils, aux tontines. Jamais avec les **enfants**.",
      "Elles sont souvent à quelques rues, avec la même **envie**."],
     "Elles sont souvent à quelques rues, avec la même envie. " + KW,
     "Dans quelle ville vivez-vous ?", "#VivreEnDiaspora"),
    ("croyance-K6f",
     "Une appli de plus sur votre téléphone ? Celle-ci veut que vous **sortiez**.",
     ["Kwemou n’est pas un réseau **social**.",
      "Sans fil ni likes, elle sert seulement à se donner **rendez-vous**.",
      "Ensuite, on la ferme et on va **dehors**."],
     "L'appli sert à se donner rendez-vous, puis tout se passe dehors. " + KW,
     "Où emmèneriez-vous une autre famille ce week-end ?", "#MoinsDEcrans"),
    ("croyance-K1f",
     "Vos enfants ont des copains à l’école. Ont-ils des copains qui leur **ressemblent** ?",
     ["À l’école, des copains, oui. Rarement des copains qui vivent la même double **culture**.",
      "Un enfant a besoin des deux : ses copains de classe, et des copains qui lui **ressemblent**.",
      "Sinon, ce qu’il ne vit qu’à la maison finit par lui paraître **bizarre**.",
      "Après un week-end au Futuroscope avec une autre famille, le fils de notre fondateur a demandé quand il reverrait son **copain**."],
     "Un enfant a besoin de ses copains de classe, et de copains qui vivent la même double culture. " + KW,
     "Vos enfants ont-ils un copain qui leur ressemble ?", "#DoubleCulture"),
    ("croyance-K7f",
     "Vous pensez que les autres familles sont trop **différentes** de la vôtre ?",
     ["On juge souvent des familles qu’on n’a jamais **vues**.",
      "Les enfants, eux, ne font pas le **tri**.",
      "Ils jouent ensemble, et leur amitié entraîne celle des **parents**."],
     "Les enfants, eux, ne font pas le tri. " + KW,
     "Qu'est-ce qui vous retient d'aller vers une autre famille ?", "#Parentalité"),
]

ANGLE_H = {  # la confiance, condition avant tout pour des parents
    "id": "H-confiance",
    "slides": [
        "Sur Kwemou, les enfants n’ont pas de **compte**.",
        "Aucune photo d’enfant n’est **publique**.",
        "Le lieu exact n’est visible que par les familles **acceptées**.",
        "Aucune donnée n’est **vendue**.",
    ],
    "hooks": [
        "Avant une sortie entre familles, un parent se pose une question : puis-je faire **confiance** ?",
        "Qui peut voir l’adresse de la sortie où vous emmenez vos **enfants** ?",
        "4 règles avant la première rencontre entre **familles**.",
        "Pour des parents, la confiance passe avant le programme de la **sortie**.",
        "Rencontrer une famille qu’on ne connaît pas encore ? D’abord, des **règles**.",
    ],
    "body": "Les enfants n'ont pas de compte, aucune photo d'enfant n'est publique, le lieu exact n'est visible que par les familles acceptées et aucune donnée n'est vendue. " + KW,
    "question": "Quelle règle compte le plus pour vous avant une rencontre ?",
    "tag": "#ConfianceParentale",
}

TRACKS = ["11-20231122.m4a", "12-20231124.m4a", "14-20231225.m4a", "15-20231230.m4a", "17-20240118.m4a"]


def caption(hook, body, question, tag, src):
    return f"{hook}\n\n{body}\n\n{question} 🌱\n\nkwemou.com/rejoindre?src={src}\n\n{TAGS} {tag}"


if __name__ == "__main__":
    made = []
    for i, (angle, hook, slides, body, q, tag) in enumerate(CROYANCES, 1):
        name = f"kw-lot07-{angle}.mp4"
        video(hook, slides, os.path.join(OUT, name), track=os.path.join(MUSIC, TRACKS[i - 1]))
        h = hook.replace("**", "")
        made.append({"fichier": name, "cle": f"lot07-{angle}", "angle": angle[:-1], "accroche": h,
                     "tiktok": caption(h, body, q, tag, "tiktok"), "instagram": caption(h, body, q, tag, "instagram")})
        print("ok", name, flush=True)
    for i, hook in enumerate(ANGLE_H["hooks"], 1):
        name = f"kw-lot07-{ANGLE_H['id']}-{i}.mp4"
        video(hook, ANGLE_H["slides"], os.path.join(OUT, name), track=os.path.join(MUSIC, TRACKS[i - 1]))
        h = hook.replace("**", "")
        made.append({"fichier": name, "cle": f"lot07-{ANGLE_H['id']}-{i}", "angle": ANGLE_H["id"], "accroche": h,
                     "tiktok": caption(h, ANGLE_H["body"], ANGLE_H["question"], ANGLE_H["tag"], "tiktok"),
                     "instagram": caption(h, ANGLE_H["body"], ANGLE_H["question"], ANGLE_H["tag"], "instagram")})
        print("ok", name, flush=True)
    json.dump(made, open(os.path.join(OUT, "lot07.json"), "w"), ensure_ascii=False, indent=1)
