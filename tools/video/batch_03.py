"""Lot 3 du playbook Kwemou (phase 1) : angle « croyance » (K4, K7 jamais testées ; K1, K3, K5 retournées en question)
+ angle « écrans » (guide, section 2 : les écrans qui isolent, et une appli qui veut qu'on la ferme).
Publiés les 06 et 07/12/2026 (TikTok en reels, Instagram en stories)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kwemou_video import video

MUSIC = "/home/claude/streetsweeper-cards/tools/tiktok/music"
OUT = "/home/claude/kwemou-visuels/videos/2026-12"
os.makedirs(OUT, exist_ok=True)

# Méthode en 5 temps (banque, section 2). Preuve seulement quand elle est réelle et écrite dans la banque :
# K4, K7, K3 s'arrêtent au temps 4 ; K1 garde la preuve validée (Futuroscope) ; K5 = les règles de confiance.
CROYANCES = [
    ("croyance-K4",
     "« Ils apprendront la **langue** plus tard. »",
     ["Plus tard, il n’y a plus **personne** avec qui la parler.",
      "Une langue se garde en la parlant avec d’autres enfants, **maintenant**.",
      "L’enfant parle la langue de ses copains. S’il n’en a aucun qui la parle, il vous répond **en français**."]),
    ("croyance-K7",
     "« Les autres familles ne sont pas **comme nous**. »",
     ["On juge des familles qu’on n’a jamais **rencontrées**.",
      "Les enfants, eux, ne font pas le **tri**.",
      "Ils jouent d’abord. Et leur amitié entraîne celle des **parents**."]),
    ("croyance-K1b",
     "Des copains à l’école, oui. Mais des copains qui leur **ressemblent** ?",
     ["À l’école, rarement des copains qui vivent la même **double culture**.",
      "Un enfant a besoin des deux : ses copains de classe et des copains qui lui **ressemblent**.",
      "Sinon, ce qu’il ne vit qu’à la maison finit par lui paraître **bizarre**.",
      "Après un week-end entre deux familles, le fils de notre fondateur a demandé quand il reverrait son **copain**."]),
    ("croyance-K3b",
     "Vous pensez être la seule famille africaine **du quartier** ?",
     ["Vous ne les voyez pas parce que rien ne vous **réunit**.",
      "Elles sont souvent à quelques rues, avec la **même envie**.",
      "On se croise aux mariages, aux deuils, aux tontines. Jamais avec les **enfants**."]),
    ("croyance-K5b",
     "Peur d’exposer vos enfants sur une **appli** ?",
     ["Kwemou n’expose pas les **enfants**.",
      "Ce sont les **parents** qui sont membres. Les enfants n’ont pas de compte.",
      "Aucune photo d’enfant n’est **publique**. Le lieu exact n’est visible que par les familles acceptées.",
      "Et aucune donnée n’est **vendue**."]),
]

ANGLE_D = {  # les écrans qui isolent, et une appli qui veut qu'on la ferme
    "id": "D-ecrans",
    "slides": [
        "Un écran occupe un enfant. Un **copain** le fait grandir.",
        "Kwemou sert à se donner **rendez-vous**. Ensuite, on ferme l’appli.",
        "Un parc, un goûter, un musée : des familles africaines, et des enfants **dehors**.",
    ],
    "hooks": [
        "Ce week-end, vos enfants ont vu plus **d’écrans** que de copains ?",
        "Une appli qui veut que vous la **fermiez**.",
        "Moins d’écrans, ça ne se décrète pas. Ça se **remplace**.",
        "Nos enfants ont des amis en ligne. Il leur manque des copains **en vrai**.",
        "Combien d’heures d’écran ce week-end ? Et combien d’heures **avec des copains** ?",
    ],
}

TRACKS = ["11-20231122.m4a", "12-20231124.m4a", "13-20231211.m4a", "05-20210321.m4a", "06-20210503.m4a"]

if __name__ == "__main__":
    made = []
    for i, (angle, hook, slides) in enumerate(CROYANCES, 1):
        name = f"kw-lot03-{angle}.mp4"
        video(hook, slides, os.path.join(OUT, name), track=os.path.join(MUSIC, TRACKS[i - 1]))
        made.append({"fichier": name, "angle": angle.rstrip("b"), "accroche": hook.replace("**", "")})
        print("ok", name, flush=True)
    for i, hook in enumerate(ANGLE_D["hooks"], 1):
        name = f"kw-lot03-{ANGLE_D['id']}-{i}.mp4"
        video(hook, ANGLE_D["slides"], os.path.join(OUT, name), track=os.path.join(MUSIC, TRACKS[i - 1]))
        made.append({"fichier": name, "angle": ANGLE_D["id"], "accroche": hook.replace("**", "")})
        print("ok", name, flush=True)
    json.dump(made, open(os.path.join(OUT, "lot03.json"), "w"), ensure_ascii=False, indent=1)
