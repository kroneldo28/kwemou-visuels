"""Lot 13 du playbook Kwemou (phase 1) : angle « croyance » (K7, la moins mesurée ; K4 et K6 ; K2 et K3, absentes du lot 12 ;
K1 et K5 mises de côté, présentes au lot 12), nouvelles accroches ;
+ angle « les écrans qui isolent, et une appli qui veut qu'on la ferme » (guide, section 2), testé au lot 3 seulement :
nouvelles diapositives et 5 nouvelles accroches, ancrées dans les vacances de Noël.
Publiés les 26 et 27/12/2026 (TikTok en reels, Instagram en stories)."""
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
# K6 et K2 = fonctionnement réel de Kwemou ; K7, K4 et K3 s'arrêtent au temps 4 (preuve non écrite ou [À FOURNIR]).
CROYANCES = [
    ("croyance-K7k",
     "« Les autres familles ne sont pas comme nous. » Les enfants, eux, jouent d’abord et **jugent après**.",
     ["On juge souvent des familles qu’on n’a jamais **rencontrées**.",
      "Les enfants, eux, ne font pas le **tri**.",
      "Ils deviennent copains, et l’amitié des enfants entraîne celle des **parents**."],
     "Les enfants ne font pas le tri, et leur amitié entraîne celle des parents. " + KW,
     "Qu'est-ce qui vous retient de rencontrer d'autres familles ?", "#Parentalité"),
    ("croyance-K4k",
     "« Ils apprendront la langue plus tard. » Plus tard, leurs copains parleront quelle **langue** ?",
     ["Plus tard, il n’y a souvent plus personne avec qui la **parler**.",
      "Une langue se garde en la parlant avec d’autres enfants, **maintenant**.",
      "Un enfant parle la langue de ses copains. Sans copain qui la parle, il répond en **français**."],
     "Une langue se garde en la parlant avec d'autres enfants, maintenant. " + KW,
     "Quelle langue de chez vous aimeriez-vous entendre vos enfants parler entre copains ?", "#LanguesAfricaines"),
    ("croyance-K6k",
     "« Encore une appli de plus sur le téléphone. » Une appli qu’on ouvre pour **sortir**.",
     ["Kwemou n’est pas un réseau **social**.",
      "C’est une appli qu’on ferme pour aller **dehors**.",
      "Ni fil ni likes : elle sert à se donner **rendez-vous**.",
      "Une famille propose une sortie. Les autres répondent « on **vient** »."],
     "Kwemou n'est pas un réseau social : c'est une appli qu'on ferme pour aller dehors. " + KW,
     "Quelle sortie aimeriez-vous faire pendant ces vacances, loin des écrans ?", "#MoinsDEcrans"),
    ("croyance-K2k",
     "« Je n’ai pas le temps d’organiser une sortie. » Une autre famille l’a peut-être déjà **fait**.",
     ["On n’a pas besoin d’organiser pour en **profiter**.",
      "On peut rejoindre la sortie d’une autre **famille**.",
      "Une famille propose, les autres viennent. Un parc ou un goûter **suffit**.",
      "Sur Kwemou, il suffit de dire « on **vient** »."],
     "Sur Kwemou, une famille propose une sortie et les autres viennent avec leurs enfants. " + KW,
     "Quelle sortie rejoindriez-vous pendant ces vacances ?", "#SortiesEnFamille"),
    ("croyance-K3k",
     "« Il n’y a pas d’autres familles africaines près de chez moi. » Elles pensent peut-être la même chose de **vous**.",
     ["On ne les voit pas parce que rien ne les **réunit**.",
      "Elles sont souvent à quelques rues, avec la même **envie**.",
      "On se croise aux mariages, aux deuils, aux tontines. Rarement avec les **enfants**."],
     "Elles sont souvent à quelques rues, avec la même envie. " + KW,
     "Dans votre ville, où croisez-vous d'autres familles africaines ?", "#VivreEnDiaspora"),
]

ANGLE_D = {  # les écrans qui isolent, et une appli qui veut qu'on la ferme (testé au lot 3 seulement ; ici pendant les vacances)
    "id": "D-ecrans",
    "slides": [
        "Pendant les vacances, les écrans remplissent vite les **journées**.",
        "Un écran occupe un enfant. Un copain le fait **grandir**.",
        "Sur Kwemou, une famille propose une **sortie** : un parc, un goûter, un musée.",
        "On ouvre l’appli pour se donner rendez-vous, puis on la **ferme**.",
    ],
    "hooks": [
        "Vacances de Noël : vos enfants passeront plus de temps avec un écran ou avec des **copains** ?",
        "Contre les écrans, une règle tient une heure. Un copain tient **tout l’après-midi**.",
        "Deux semaines de vacances. Combien d’après-midi **dehors** ?",
        "Un enfant qui a un copain à côté oublie souvent la **tablette**.",
        "Une appli pour les vacances qui veut que vos enfants soient **dehors**.",
    ],
    "body": "Sur Kwemou, une famille propose une sortie et d'autres familles viennent avec leurs enfants. " + KW,
    "question": "Quelle sortie sans écran aimeriez-vous faire avec d'autres familles ces vacances ?",
    "tag": "#MoinsDEcrans",
}

TRACKS = ["16-20231231.m4a", "17-20240118.m4a", "18-20240125.m4a", "19-20240126.m4a", "01-20140214.m4a"]


def caption(hook, body, question, tag, src):
    return f"{hook}\n\n{body}\n\n{question} 🌱\n\nkwemou.com/rejoindre?src={src}\n\n{TAGS} {tag}"


if __name__ == "__main__":
    made = []
    for i, (angle, hook, slides, body, q, tag) in enumerate(CROYANCES, 1):
        name = f"kw-lot13-{angle}.mp4"
        video(hook, slides, os.path.join(OUT, name), track=os.path.join(MUSIC, TRACKS[i - 1]))
        h = hook.replace("**", "")
        made.append({"fichier": name, "cle": f"lot13-{angle}", "angle": angle[:-1], "accroche": h,
                     "tiktok": caption(h, body, q, tag, "tiktok"), "instagram": caption(h, body, q, tag, "instagram")})
        print("ok", name, flush=True)
    for i, hook in enumerate(ANGLE_D["hooks"], 1):
        name = f"kw-lot13-{ANGLE_D['id']}-{i}.mp4"
        video(hook, ANGLE_D["slides"], os.path.join(OUT, name), track=os.path.join(MUSIC, TRACKS[i - 1]))
        h = hook.replace("**", "")
        made.append({"fichier": name, "cle": f"lot13-{ANGLE_D['id']}-{i}", "angle": ANGLE_D["id"], "accroche": h,
                     "tiktok": caption(h, ANGLE_D["body"], ANGLE_D["question"], ANGLE_D["tag"], "tiktok"),
                     "instagram": caption(h, ANGLE_D["body"], ANGLE_D["question"], ANGLE_D["tag"], "instagram")})
        print("ok", name, flush=True)
    json.dump(made, open(os.path.join(OUT, "lot13.json"), "w"), ensure_ascii=False, indent=1)
