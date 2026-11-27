#!/usr/bin/env python3
# Source du cours prêt à l'emploi « CEJM — Éval de droit » → data/cejm-eval-droit.json
# Fiche de révision fournie par l'utilisateur (contrat de travail, clause de non-concurrence…)
# Usage : python3 scripts/packs/cejm_eval_droit.py
import json, os

TITLE = "CEJM — Éval de droit"
SUBJECT = "CEJM"

COURSE = r"""
> 📌 Fiche de révision : **contrat de travail et clause de non-concurrence**. Fil rouge : Lucas, développeur salarié de la société WebNova.

## 1. Les bases du droit

- **Personne physique** : un être humain (ex. : Lucas).
- **Personne morale** : un groupement doté de la personnalité juridique, comme une société (ex. : WebNova).
- Les deux ont des **droits** et des **obligations**.

### Les sources du droit
- **La loi** : les textes votés, regroupés dans des **codes** (Code du travail, Code civil…).
- **La jurisprudence** : l'ensemble des **décisions des juges**, surtout de la **Cour de cassation**, qui **interprètent la loi**.

### L'organisation judiciaire en droit du travail

```flux
Conseil de prud'hommes -> Cour d'appel -> Cour de cassation (chambre sociale)
```

- Le litige entre un salarié et son employeur va devant le **conseil de prud'hommes**.
- Puis en appel devant la **cour d'appel**.
- Puis en cassation devant la **Cour de cassation (chambre sociale)**, qui vérifie **seulement l'application du droit** (elle ne rejuge pas les faits).

## 2. Le contrat de travail

Un contrat de travail existe quand on trouve **trois éléments** :

1. une **prestation de travail** ;
2. une **rémunération** ;
3. un **lien de subordination** : l'employeur **donne des ordres**, **contrôle** le travail et peut **sanctionner**. C'est le **critère décisif**.

Le **CDI** est la **forme normale** du contrat de travail.

### Les clauses à connaître

| Clause | Rôle | Contrepartie financière obligatoire ? |
|---|---|---|
| **Non-concurrence** | interdit au salarié de travailler pour un **concurrent après son départ** | **oui** |
| **Confidentialité** | interdit de **divulguer** les informations de l'entreprise | **non** : elle n'empêche pas de travailler |
| **Mobilité** | permet à l'employeur de **changer le lieu de travail** dans une **zone définie** | non |

- **Obligation de loyauté** : pendant le contrat, le salarié ne doit pas **nuire à son employeur** (ex. : détourner ses clients). Elle existe même sans clause.

## 3. La clause de non-concurrence

Elle n'est valable que si elle remplit **5 conditions cumulatives** (Cour de cassation, chambre sociale, **10 juillet 2002**). **Une seule manque, et la clause est nulle.**

| # | Condition | Mot clé |
|---|---|---|
| 1 | Elle est **indispensable à la protection des intérêts légitimes** de l'entreprise | **Intérêts** |
| 2 | Elle est **limitée dans le temps** | **Temps** |
| 3 | Elle est **limitée dans l'espace** | **Espace** |
| 4 | Elle **tient compte de l'emploi** du salarié : elle ne doit pas l'empêcher de travailler dans son métier | **Emploi** |
| 5 | Elle prévoit une **contrepartie financière** versée au salarié | **Argent** |

> 💡 Moyen mnémotechnique : **Intérêts, Temps, Espace, Emploi, Argent**.

- **Fondement** : toute restriction à une liberté du salarié (ici, la **liberté de travailler**) doit être **justifiée et proportionnée** (art. **L1121-1** du Code du travail).
- **Si la clause est valable et que le salarié la viole** :
  - il **rembourse la contrepartie** financière ;
  - il peut payer des **dommages et intérêts** ;
  - le juge peut lui **ordonner d'arrêter l'activité concurrente**.
- **Si la clause est nulle** : le salarié peut travailler librement pour un concurrent (il reste tenu par la confidentialité et ne doit pas faire de concurrence déloyale).

## 4. La démission

- **Définition** : rupture du **CDI** à l'**initiative du salarié**. **Aucun motif** n'est exigé.
- **Condition** : une **volonté claire et non équivoque** de partir (pas sous le coup de la colère ou de la pression).
- **Préavis** : le salarié doit en principe continuer à travailler un certain temps. La durée est fixée par la **convention collective** ou le **contrat**. L'employeur peut l'en **dispenser**.
- **Chômage** : en principe **pas d'allocations** après une démission, car le départ est **volontaire**. Exceptions : démission dite **« légitime »**, démission pour un **projet de reconversion professionnelle**.

## 5. Propriété intellectuelle du logiciel

- Un logiciel est protégé par le **droit d'auteur**, **sans dépôt**.
- Quand un **salarié** crée un logiciel **dans l'exercice de ses fonctions**, les **droits patrimoniaux** (exploiter, vendre, modifier) appartiennent à l'**employeur** (art. **L113-9** du Code de la propriété intellectuelle).
- **Conséquence** : un développeur qui part **ne peut pas réutiliser ce code ailleurs**. Sinon, c'est une **contrefaçon**.

## 6. Management et économie

- **Capital humain** : les **compétences et savoir-faire** des salariés. Dans une **ESN**, c'est la **ressource principale**.
- **Marché du travail en tension** : il y a **plus d'offres d'emploi que de candidats** (cas des métiers du numérique). Conséquences : **recrutement difficile**, **turnover élevé**, salariés **en position de force** pour négocier.
- **Fidélisation** : tout ce qui donne envie aux salariés de **rester**. Leviers : **rémunération** et avantages, **formation**, **évolution de carrière**, **télétravail**, **projets motivants**, **marque employeur** (image de l'entreprise auprès des candidats et salariés).
- **La clause de non-concurrence comme outil de management** :

| ✅ Avantages | ❌ Limites |
|---|---|
| **protège** l'entreprise (clients, savoir-faire) | elle **coûte** (contrepartie financière) |
| **dissuade** les départs vers un concurrent | elle peut **dégrader le climat social** |
| | elle **ne retient pas** un salarié démotivé |

## 7. Méthode de la question juridique

```flux
1. Faits -> 2. Problème juridique -> 3. Règles de droit -> 4. Application aux faits -> 5. Solution
```

1. **Faits** : résumer la situation **en termes juridiques** (qui ? quel contrat ? quel conflit ?).
2. **Problème juridique** : une **question générale**, **sans les noms** des personnes.
3. **Règles de droit** : citer les **textes** et la **jurisprudence** des annexes, et **expliquer** ce qu'ils disent.
4. **Application aux faits** : vérifier **chaque condition une par une** avec les éléments du cas.
5. **Solution** : **répondre clairement** à la question posée.

> ⚠️ **Piège à éviter** : ne pas oublier l'**étape 4**. Recopier les règles sans les appliquer au cas ne rapporte presque aucun point.

### Exemple rédigé
**Faits** : Lucas, développeur en CDI chez WebNova (société, personne morale), démissionne pour rejoindre un concurrent. Son contrat contient une clause de non-concurrence de 2 ans, en France entière, **sans contrepartie financière**.

**Problème juridique** : une clause de non-concurrence qui ne prévoit aucune contrepartie financière est-elle opposable au salarié ?

**Règles** : selon l'art. L1121-1 du Code du travail, une restriction à une liberté du salarié doit être justifiée et proportionnée. La Cour de cassation (10 juillet 2002) exige 5 conditions cumulatives : protection des intérêts légitimes, limitation dans le temps, limitation dans l'espace, prise en compte de l'emploi du salarié et contrepartie financière.

**Application** : en l'espèce, la clause est limitée dans le temps (2 ans) et dans l'espace (France)… **mais** elle ne prévoit **aucune contrepartie financière**. Une condition manque.

**Solution** : la clause est **nulle** ; Lucas peut travailler pour le concurrent. Il ne peut cependant pas réutiliser le code développé pour WebNova (droits de l'employeur, art. L113-9 CPI).
"""

F = []
def card(front, back):
    F.append({"front": front, "back": back.strip()})

card("Personne physique ou personne morale ?", r"""
| | Exemple |
|---|---|
| **Personne physique** | un ==être humain== (Lucas) |
| **Personne morale** | un ==groupement== avec la personnalité juridique (la société WebNova) |

> 📌 Les deux ont des **droits** et des **obligations**.
""")

card("Quelles sont les sources du droit ?", r"""
| Source | C'est… |
|---|---|
| **La loi** | textes votés, regroupés dans des ==codes== (Code du travail, Code civil) |
| **La jurisprudence** | les ==décisions des juges==, surtout la Cour de cassation, qui interprètent la loi |
""")

card("Quel parcours pour un litige en droit du travail ?", r"""
```flux
Conseil de prud'hommes -> Cour d'appel -> Cour de cassation (ch. sociale)
```

> ⚠️ La Cour de cassation ==ne rejuge pas les faits== : elle vérifie seulement l'**application du droit**.
""")

card("Quels sont les 3 éléments du contrat de travail ?", r"""
1. une **prestation de travail**
2. une **rémunération**
3. un ==lien de subordination== : ordres, contrôle, sanction

> 📌 Le lien de subordination est le ==critère décisif==.

Le **CDI** est la **forme normale** du contrat de travail.
""")

card("Non-concurrence, confidentialité, mobilité : quelle différence ?", r"""
| Clause | Rôle |
|---|---|
| **Non-concurrence** | pas de concurrent ==après le départ== → ==contrepartie obligatoire== |
| **Confidentialité** | ne pas divulguer les infos → pas de contrepartie |
| **Mobilité** | changer le lieu dans une ==zone définie== |

> 💡 **Loyauté** : même sans clause, ne pas nuire à l'employeur (ex. : détourner ses clients).
""")

card("Quelles sont les 5 conditions de la clause de non-concurrence ?", r"""
==Cumulatives== (Cass. soc., 10 juillet 2002) :

| # | Condition |
|---|---|
| 1 | **Intérêts** légitimes de l'entreprise |
| 2 | limitée dans le **Temps** |
| 3 | limitée dans l'**Espace** |
| 4 | tient compte de l'**Emploi** du salarié |
| 5 | contrepartie financière (**Argent**) |

> ⚠️ Une seule manque → clause ==nulle==.
""")

card("Sur quel article repose la clause de non-concurrence ?", r"""
==Art. L1121-1 du Code du travail== :

toute restriction à une **liberté du salarié** (ici, la liberté de travailler) doit être ==justifiée== et ==proportionnée==.
""")

card("Que risque le salarié qui viole une clause valable ?", r"""
```flux
Clause valable + violation -> Rembourser la contrepartie -> Dommages et intérêts -> Arrêt de l'activité concurrente
```

> 💡 Si la clause est **nulle**, le salarié peut travailler librement chez un concurrent.
""")

card("La démission : définition, condition, préavis", r"""
| | |
|---|---|
| **Définition** | rupture du CDI à l'initiative du ==salarié==, sans motif |
| **Condition** | volonté ==claire et non équivoque== |
| **Préavis** | fixé par la convention collective ou le contrat ; l'employeur peut en ==dispenser== |

> ⚠️ Pas de démission valable sous le coup de la colère ou de la pression.
""")

card("A-t-on droit au chômage après une démission ?", r"""
==En principe non== : le départ est **volontaire**.

**Exceptions :**
- démission **« légitime »**
- démission pour un **projet de reconversion professionnelle**
""")

card("À qui appartient le logiciel créé par un salarié ?", r"""
- Protégé par le **droit d'auteur**, ==sans dépôt==
- Créé dans l'exercice de ses fonctions → droits patrimoniaux à l'==employeur== (art. **L113-9 CPI**)

> ⚠️ Le développeur qui part ne peut pas réutiliser ce code : sinon ==contrefaçon==.
""")

card("Capital humain et marché du travail en tension", r"""
**Capital humain** : ==compétences et savoir-faire== des salariés (ressource principale d'une ESN).

**Marché en tension** = ==plus d'offres d'emploi que de candidats== :
- recrutement difficile
- turnover élevé
- salariés en position de force
""")

card("Comment fidéliser les salariés ?", r"""
| Levier | |
|---|---|
| **Rémunération** | salaire, avantages |
| **Formation** | |
| **Évolution de carrière** | |
| **Télétravail** | |
| **Projets motivants** | |
| **Marque employeur** | ==image== de l'entreprise auprès des candidats |
""")

card("La clause de non-concurrence, bon outil de management ?", r"""
| ✅ | ❌ |
|---|---|
| ==protège== l'entreprise | ==coûte== (contrepartie) |
| ==dissuade== les départs | dégrade le climat social |
| | ne retient pas un salarié ==démotivé== |
""")

card("Quelles sont les 5 étapes de la question juridique ?", r"""
```flux
Faits -> Problème juridique -> Règles -> Application -> Solution
```

| Étape | Astuce |
|---|---|
| **Problème** | question générale, ==sans les noms== |
| **Règles** | textes + jurisprudence des annexes |
| **Application** | ==chaque condition une par une== |

> ⚠️ Oublier l'**étape 4** = presque aucun point.
""")

Q = []
def add(**q):
    q.setdefault("context", "")
    Q.append(q)

add(type="assoc", q="Associe chaque exemple à sa catégorie.", pairs=[
    {"left": "Lucas, développeur", "right": "Personne physique"},
    {"left": "La société WebNova", "right": "Personne morale"},
    {"left": "Le Code du travail", "right": "Loi"},
    {"left": "Un arrêt de la Cour de cassation", "right": "Jurisprudence"}],
    explain="Personne physique = être humain ; personne morale = groupement doté de la personnalité juridique. La loi est votée ; la jurisprudence vient des juges.")
add(type="ordre", q="Remets dans l'ordre le parcours d'un litige en droit du travail.", items=["Conseil de prud'hommes", "Cour d'appel", "Cour de cassation (chambre sociale)"],
    explain="1re instance aux prud'hommes, appel devant la cour d'appel, puis pourvoi en cassation.")
add(type="vf", q="La Cour de cassation rejuge les faits de l'affaire.", answer=False,
   explain="Faux : elle vérifie seulement l'application du droit.")
add(type="multi", q="Quels sont les 3 éléments du contrat de travail ?", choices=["Une prestation de travail", "Une rémunération", "Un lien de subordination", "Un écrit signé", "Une clause de non-concurrence"], answers=[0, 1, 2],
    explain="Prestation, rémunération, lien de subordination. Le CDI n'exige pas forcément d'écrit, et les clauses sont facultatives.")
add(type="qcm", q="Quel est le critère décisif du contrat de travail ?", choices=["La rémunération", "Le lien de subordination", "La durée du contrat", "Le lieu de travail"], answer=1,
    explain="Le lien de subordination : l'employeur donne des ordres, contrôle et peut sanctionner.")
add(type="trou", q="Le ___ est la forme normale du contrat de travail.", answers=["CDI", "contrat à durée indéterminée"],
    explain="Le contrat à durée indéterminée est la règle ; le CDD est l'exception.")
add(type="assoc", q="Associe chaque clause à son rôle.", pairs=[
    {"left": "Non-concurrence", "right": "Interdit de travailler pour un concurrent après le départ"},
    {"left": "Confidentialité", "right": "Interdit de divulguer les informations de l'entreprise"},
    {"left": "Mobilité", "right": "Permet de changer le lieu de travail dans une zone définie"}],
    explain="Seule la clause de non-concurrence exige une contrepartie financière, car elle empêche de travailler.")
add(type="qcm", q="Pourquoi la clause de confidentialité n'exige-t-elle pas de contrepartie financière ?", choices=["Parce qu'elle est illégale", "Parce qu'elle n'empêche pas le salarié de travailler", "Parce qu'elle ne s'applique qu'aux cadres", "Parce qu'elle est toujours limitée à 1 an"], answer=1,
    explain="Elle interdit seulement de divulguer des informations ; elle ne restreint pas la liberté de travailler.")
add(type="qcm", context="Pendant son contrat, Lucas propose aux clients de WebNova de travailler directement avec lui le soir.",
    q="Quelle obligation ne respecte-t-il pas ?", choices=["L'obligation de loyauté", "La clause de mobilité", "Le préavis", "Le droit d'auteur"], answer=0,
    explain="Le salarié ne doit pas nuire à son employeur, par exemple en détournant ses clients. Cette obligation existe même sans clause.")
add(type="multi", q="Quelles sont les conditions de validité d'une clause de non-concurrence ?", choices=["Indispensable à la protection des intérêts légitimes de l'entreprise", "Limitée dans le temps", "Limitée dans l'espace", "Tenir compte de l'emploi du salarié", "Prévoir une contrepartie financière", "Être signée devant un juge"], answers=[0, 1, 2, 3, 4],
    explain="5 conditions cumulatives (Cass. soc., 10 juillet 2002) : Intérêts, Temps, Espace, Emploi, Argent.")
add(type="trou", q="Moyen mnémotechnique des 5 conditions : Intérêts, Temps, Espace, Emploi, ___.", answers=["Argent", "contrepartie", "contrepartie financière"],
    explain="Argent = la contrepartie financière versée au salarié.")
add(type="qcm", q="Que se passe-t-il si une seule des 5 conditions manque ?", choices=["La clause est réduite par le juge", "La clause est nulle", "Le salarié doit payer une amende", "Rien, si les 4 autres sont respectées"], answer=1,
    explain="Les conditions sont cumulatives : une seule manque et la clause est nulle.")
add(type="qcm", q="Sur quel article repose l'exigence de proportionnalité des restrictions aux libertés du salarié ?", choices=["Art. 1240 du Code civil", "Art. L1121-1 du Code du travail", "Art. L113-9 du CPI", "Art. 1128 du Code civil"], answer=1,
    explain="Art. L1121-1 C. trav. : une restriction doit être justifiée par la nature de la tâche et proportionnée au but recherché.")
add(type="qcm", context="La clause de non-concurrence de Lucas interdit de travailler pour un concurrent pendant 2 ans, en France entière, mais ne prévoit aucune contrepartie financière.",
    q="Lucas peut-il rejoindre un concurrent ?", choices=["Non, la clause est valable", "Oui, la clause est nulle car la contrepartie financière manque", "Oui, mais seulement après 2 ans", "Non, sauf accord du juge"], answer=1,
    explain="La contrepartie financière est l'une des 5 conditions cumulatives : sans elle, la clause est nulle et Lucas est libre.")
add(type="qcm", context="Une clause interdit à un développeur d'exercer tout métier de l'informatique, partout dans le monde, pendant 10 ans, avec une petite contrepartie.",
    q="Quelle(s) condition(s) pose(nt) problème ?", choices=["Seulement la contrepartie", "La limitation dans le temps et dans l'espace, et la prise en compte de l'emploi", "Aucune, la clause est valable", "Seulement l'intérêt légitime"], answer=1,
    explain="10 ans et le monde entier ne sont pas une vraie limite ; interdire tout métier de l'informatique l'empêche de travailler dans son métier. La clause est nulle.")
add(type="multi", q="Lucas viole une clause de non-concurrence valable. Que risque-t-il ?", choices=["Rembourser la contrepartie financière", "Payer des dommages et intérêts", "Être obligé d'arrêter l'activité concurrente", "Une peine de prison", "Perdre son diplôme"], answers=[0, 1, 2],
    explain="Ce sont des sanctions civiles : remboursement, dommages et intérêts, cessation ordonnée par le juge.")
add(type="qcm", q="Qu'est-ce qu'une démission ?", choices=["Une rupture du CDI à l'initiative de l'employeur", "Une rupture du CDI à l'initiative du salarié, sans motif exigé", "Une rupture d'un commun accord", "La fin d'un CDD"], answer=1,
    explain="Le salarié n'a pas à justifier sa démission.")
add(type="qcm", context="Après une dispute avec son manager, Lucas crie « Je démissionne ! » puis revient travailler le lendemain.",
    q="Sa démission est-elle valable ?", choices=["Oui, il l'a dit", "Non, la volonté doit être claire et non équivoque, pas sous le coup de la colère", "Oui, si un témoin était présent", "Non, une démission doit toujours être motivée"], answer=1,
    explain="Une démission exige une volonté claire et non équivoque ; un coup de colère ne suffit pas.")
add(type="vf", q="L'employeur peut dispenser le salarié démissionnaire d'effectuer son préavis.", answer=True,
   explain="Vrai. La durée du préavis est fixée par la convention collective ou le contrat, et l'employeur peut en dispenser le salarié.")
add(type="multi", q="Dans quels cas un salarié démissionnaire peut-il toucher le chômage ?", choices=["Démission « légitime »", "Démission pour un projet de reconversion professionnelle", "Toute démission", "Démission pour partir en vacances"], answers=[0, 1],
    explain="En principe pas d'allocations (départ volontaire), sauf démission légitime ou projet de reconversion professionnelle.")
add(type="qcm", context="Lucas a développé un module de paiement pour WebNova pendant ses heures de travail. Il veut le réutiliser chez son nouvel employeur.",
    q="En a-t-il le droit ?", choices=["Oui, il en est l'auteur", "Non : les droits patrimoniaux appartiennent à WebNova, ce serait une contrefaçon", "Oui, s'il change le nom du module", "Oui, car le logiciel n'a pas été déposé"], answer=1,
    explain="Art. L113-9 CPI : les droits patrimoniaux sur un logiciel créé par un salarié dans ses fonctions appartiennent à l'employeur. Aucun dépôt n'est nécessaire.")
add(type="vf", q="Un logiciel doit être déposé pour être protégé par le droit d'auteur.", answer=False,
   explain="Faux : le droit d'auteur protège le logiciel sans dépôt.")
add(type="qcm", q="Que signifie « marché du travail en tension » ?", choices=["Il y a plus de candidats que d'offres d'emploi", "Il y a plus d'offres d'emploi que de candidats", "Les salaires baissent", "Les grèves sont nombreuses"], answer=1,
    explain="C'est le cas des métiers du numérique : recrutement difficile, turnover élevé, salariés en position de force.")
add(type="trou", q="Les compétences et savoir-faire des salariés forment le capital ___.", answers=["humain"],
    explain="Dans une ESN, le capital humain est la ressource principale.")
add(type="multi", q="Quels sont des leviers de fidélisation des salariés ?", choices=["La formation", "L'évolution de carrière", "Le télétravail", "La marque employeur", "La suppression des primes"], answers=[0, 1, 2, 3],
    explain="Rémunération, formation, carrière, télétravail, projets motivants et marque employeur donnent envie de rester.")
add(type="multi", q="Quelles sont les limites de la clause de non-concurrence comme outil de management ?", choices=["Elle coûte (contrepartie financière)", "Elle peut dégrader le climat social", "Elle ne retient pas un salarié démotivé", "Elle est toujours illégale"], answers=[0, 1, 2],
    explain="Elle protège et dissuade, mais elle a un coût et ne remplace pas une vraie politique de fidélisation.")
add(type="ordre", q="Remets les étapes de la question juridique dans l'ordre.", items=["Faits", "Problème juridique", "Règles de droit", "Application aux faits", "Solution"],
    explain="L'étape 4 (application, condition par condition) est celle qu'on oublie le plus souvent.")
add(type="qcm", q="Quel problème juridique est correctement formulé ?", choices=["Lucas peut-il aller chez le concurrent ?", "Une clause de non-concurrence sans contrepartie financière est-elle valable ?", "WebNova a-t-elle raison ?", "Que dit l'article L1121-1 ?"], answer=1,
    explain="Le problème juridique est une question générale, sans les noms des personnes.")
add(type="vf", q="Recopier les règles de droit sans les appliquer au cas suffit pour avoir la majorité des points.", answer=False,
   explain="Faux : sans l'application aux faits (étape 4), la réponse ne rapporte presque aucun point.")

data = {"title": TITLE, "subject": SUBJECT, "course": COURSE.strip(), "flashcards": F, "quiz": Q}
out = os.path.join(os.path.dirname(__file__), "..", "..", "data", "cejm-eval-droit.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
types = {}
for q in Q:
    types[q["type"]] = types.get(q["type"], 0) + 1
print(f"{len(F)} flashcards, {len(Q)} questions {types}")
