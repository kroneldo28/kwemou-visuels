"""Lot 10 du playbook Kwemou (phase 1) : angle « croyance » (K4 et K6, absentes du lot 9 ; K1, K2 et K3 avec de
nouvelles accroches ; K7 mise de côté ce lot-ci, ses deux dernières vidéos TikTok, lot 6 et lot 9, ne sont pas parties) ;
+ angle « l'enfant qui a besoin de se voir chez les autres (l'Effet Miroir) » (guide, section 2). Tous les angles de la
section 2 ont déjà été testés : on reprend celui qui a la meilleure moyenne de vues TikTok (lot 8, 251 vues en moyenne
au 19/12), mêmes diapositives, 5 nouvelles accroches.
Publiés les 20 et 21/12/2026 (TikTok en reels, Instagram en stories)."""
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
# K1 = week-end au Futuroscope (validé le 02/12) ; K2 et K6 = fonctionnement réel de Kwemou ;
# K3 et K4 s'arrêtent au temps 4 (preuve [À FOURNIR] ou scène vécue non écrite).
CROYANCES = [
    ("croyance-K4h",
     "« Ils apprendront la langue plus tard. » Plus tard, qui la parlera avec **eux** ?",
     ["Plus tard, il n’y a souvent plus personne avec qui la **parler**.",
      "Une langue se garde en la parlant avec d’autres enfants, **maintenant**.",
      "Un enfant parle la langue de ses copains. Sans copain qui la parle, il répond en **français**."],
     "Une langue se garde en la parlant avec d'autres enfants, maintenant. " + KW,
     "Dans quelle langue aimeriez-vous entendre vos enfants jouer ?", "#LanguesAfricaines"),
    ("croyance-K6h",
     "« Encore une appli de plus sur le téléphone. » Celle-ci n’est pas un réseau **social**.",
     ["Kwemou n’a ni fil ni **likes**.",
      "Elle sert à se donner **rendez-vous**.",
      "Ensuite, on la ferme, et tout se passe **dehors**."],
     "L'appli sert à se donner rendez-vous, puis on la ferme pour aller dehors. " + KW,
     "Quel endroit de votre ville vos enfants aimeraient-ils découvrir avec d'autres familles ?", "#MoinsDEcrans"),
    ("croyance-K1h",
     "Vos enfants ont des copains à l’école. Lequel vit la même double **culture** ?",
     ["Des copains, oui. Rarement des copains qui vivent la même double **culture**.",
      "Un enfant a besoin des deux : ses copains de classe, et des copains qui lui **ressemblent**.",
      "Ce qu’il ne vit qu’à la maison finit par lui paraître bizarre, s’il ne le voit jamais **ailleurs**.",
      "En avril, deux familles ont passé un week-end au Futuroscope. Les enfants ne voulaient plus se **quitter**."],
     "Un enfant a besoin de ses copains de classe, et de copains qui vivent la même double culture. " + KW,
     "Vos enfants ont-ils un copain qui vit la même double culture ?", "#DoubleCulture"),
    ("croyance-K2i",
     "« Je n’ai pas le temps d’organiser une sortie. » Laissez une autre famille **inviter**.",
     ["On n’a pas besoin d’organiser pour en **profiter**.",
      "Une famille propose une sortie, les autres **viennent**.",
      "Un parc, un goûter, un musée : il suffit de dire « on **vient** »."],
     "Une famille propose une sortie, les autres viennent avec leurs enfants. " + KW,
     "Quelle sortie aimeriez-vous rejoindre pendant les vacances ?", "#SortiesEnFamille"),
    ("croyance-K3i",
     "« Il n’y a pas d’autres familles africaines près de chez moi. » Ou rien ne vous a encore **réunis** ?",
     ["On ne les voit pas, parce que rien ne les **réunit**.",
      "Elles sont souvent à quelques rues, avec la même **envie**.",
      "On se croise aux mariages, aux deuils, aux tontines. Rarement avec les **enfants**."],
     "Elles sont souvent à quelques rues, avec la même envie. " + KW,
     "Dans quelle ville aimeriez-vous rencontrer d'autres familles ?", "#VivreEnDiaspora"),
]

ANGLE_A = {  # l'enfant qui a besoin de se voir chez les autres (l'Effet Miroir), mêmes diapositives que le lot 8
    "id": "A-miroir",
    "slides": [
        "Un enfant a besoin de se voir chez les **autres**.",
        "Sinon, ce qu’il ne vit qu’à la maison finit par lui paraître **bizarre**.",
        "Avec d’autres familles africaines, la langue, la cuisine et les fêtes deviennent **normales**.",
    ],
    "hooks": [
        "Votre enfant est-il le seul de sa classe à parler une autre langue à la **maison** ?",
        "Ce que votre enfant vit à la maison, le voit-il chez ses **copains** ?",
        "Pour un enfant, se voir chez les autres, ça change **tout**.",
        "Le plat du dimanche, la langue des grands-parents : votre enfant en parle-t-il à ses **copains** ?",
        "Votre enfant a-t-il un copain qui comprend sa maison sans qu’il ait à **expliquer** ?",
    ],
    "body": "Un enfant a besoin de se voir chez les autres. " + KW,
    "question": "Où vos enfants voient-ils des enfants qui leur ressemblent ?",
    "tag": "#DoubleCulture",
}

TRACKS = ["01-20140214.m4a", "02-20190307.m4a", "03-20190314.m4a", "04-20190318.m4a", "05-20210321.m4a"]


def caption(hook, body, question, tag, src):
    return f"{hook}\n\n{body}\n\n{question} 🌱\n\nkwemou.com/rejoindre?src={src}\n\n{TAGS} {tag}"


if __name__ == "__main__":
    made = []
    for i, (angle, hook, slides, body, q, tag) in enumerate(CROYANCES, 1):
        name = f"kw-lot10-{angle}.mp4"
        video(hook, slides, os.path.join(OUT, name), track=os.path.join(MUSIC, TRACKS[i - 1]))
        h = hook.replace("**", "")
        made.append({"fichier": name, "cle": f"lot10-{angle}", "angle": angle[:-1], "accroche": h,
                     "tiktok": caption(h, body, q, tag, "tiktok"), "instagram": caption(h, body, q, tag, "instagram")})
        print("ok", name, flush=True)
    for i, hook in enumerate(ANGLE_A["hooks"], 1):
        name = f"kw-lot10-{ANGLE_A['id']}-{i}.mp4"
        video(hook, ANGLE_A["slides"], os.path.join(OUT, name), track=os.path.join(MUSIC, TRACKS[i - 1]))
        h = hook.replace("**", "")
        made.append({"fichier": name, "cle": f"lot10-{ANGLE_A['id']}-{i}", "angle": ANGLE_A["id"], "accroche": h,
                     "tiktok": caption(h, ANGLE_A["body"], ANGLE_A["question"], ANGLE_A["tag"], "tiktok"),
                     "instagram": caption(h, ANGLE_A["body"], ANGLE_A["question"], ANGLE_A["tag"], "instagram")})
        print("ok", name, flush=True)
    json.dump(made, open(os.path.join(OUT, "lot10.json"), "w"), ensure_ascii=False, indent=1)
