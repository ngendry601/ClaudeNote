#!/usr/bin/env python3
# Source du cours prêt à l'emploi « CEJM — Management » → data/cejm-management.json
# Usage : python3 scripts/packs/cejm_management.py
import json, os

TITLE = "CEJM — Management"
SUBJECT = "CEJM"

COURSE = r"""
## 0. Méthode : répondre à une question de management

- **Identifier** la notion demandée (finalité, stratégie, structure, style de direction…).
- **Repérer dans le document** les indices qui la justifient : une réponse de management sans élément du sujet ne vaut presque rien.
- **Justifier** avec le vocabulaire du cours et, si possible, un **auteur** ou un **outil** (SWOT, Porter…).

```flux
Notion du cours -> Indice dans le document -> Justification -> Conclusion
```

> 💡 Formule type : « L'entreprise X met en œuvre une stratégie de **différenciation** ; **en effet**, le document indique que… ».

## 1. L'entreprise et les organisations

### Les types d'organisations

| Organisation | Finalité principale | Exemple |
|---|---|---|
| **Entreprise privée** | **lucrative** : réaliser du profit | ESN, start-up |
| **Organisation publique** | **intérêt général** | mairie, hôpital, lycée |
| **Association** | non lucrative : objet social, solidarité | association sportive, ONG |
| **Entreprise de l'économie sociale et solidaire (ESS)** | utilité sociale, gouvernance démocratique | coopérative (SCOP), mutuelle |

- **Finalités** de l'entreprise : **économique** (profit, croissance, pérennité), **sociale** (emplois, conditions de travail), **sociétale** (environnement, territoire).
- **Objectifs** : traduction **chiffrée et datée** des finalités (ex. : « augmenter le CA de 10 % en 2027 »).
- **Société à mission** (loi PACTE 2019) : entreprise qui inscrit dans ses statuts une **raison d'être** et des objectifs sociaux et environnementaux.

### Les parties prenantes
- **Parties prenantes** : acteurs **concernés** par l'activité de l'entreprise, qui peuvent l'influencer ou être influencés par elle.
- **Internes** : dirigeants, salariés, actionnaires (associés). **Externes** : clients, fournisseurs, banques, État, concurrents, associations, riverains.
- Leurs **intérêts peuvent diverger** (actionnaires : dividendes ; salariés : salaires ; clients : prix bas) → le manager doit **arbitrer**.
- **Gouvernance** : manière dont l'entreprise est dirigée et contrôlée (répartition des pouvoirs entre dirigeants, actionnaires, autres parties prenantes).

### La responsabilité sociétale des entreprises (RSE)
- **RSE** : intégration **volontaire** des préoccupations **sociales et environnementales** dans l'activité et les relations avec les parties prenantes.
- Exemples numériques : **sobriété numérique** (éco-conception des logiciels, allonger la durée de vie du matériel), **accessibilité** des applications, **inclusion**, **éthique de l'IA**.
- **Reporting extra-financier** : les grandes entreprises publient des informations sur leurs impacts (directive européenne **CSRD**).

## 2. Le management et la décision

### Le management
- **Management** : ensemble des techniques pour **diriger, organiser et piloter** une organisation afin d'atteindre ses objectifs.
- **Fonctions du manager** (Fayol, 1916) : **prévoir, organiser, commander, coordonner, contrôler**.
- **Management stratégique** (orientations à long terme, direction générale) / **management opérationnel** (gestion quotidienne des équipes et des ressources).

### Les niveaux de décision (Ansoff)

| Décision | Horizon | Qui | Exemple |
|---|---|---|---|
| **Stratégique** | long terme, engage l'avenir | direction générale | se lancer dans le cloud, racheter un concurrent |
| **Tactique** (administrative) | moyen terme | cadres, managers intermédiaires | recruter 3 développeurs, choisir un fournisseur |
| **Opérationnelle** | court terme, répétitive | employés, chefs d'équipe | planifier les interventions de la semaine |

- **Processus de décision** (Simon) : **intelligence** (identifier le problème, s'informer) → **modélisation** (imaginer des solutions) → **choix** → **évaluation**.
- **Rationalité limitée** (Simon) : le décideur ne dispose jamais de toute l'information ni du temps nécessaire ; il choisit la **première solution satisfaisante**, pas la solution optimale.
- **Système d'information (SI)** : collecte, stocke, traite et diffuse l'information pour **aider à la décision** (ERP/PGI, CRM, tableaux de bord, données).

## 3. Le diagnostic stratégique

```flux
Diagnostic externe (PESTEL, Porter) + Diagnostic interne (ressources, compétences) -> SWOT -> Choix stratégique
```

### Le diagnostic externe
- **PESTEL** : les facteurs du **macro-environnement** — **P**olitiques, **É**conomiques, **S**ocioculturels, **T**echnologiques, **É**cologiques, **L**égaux.
- **Les 5 forces de Porter** (1979) : ce qui détermine l'**intensité concurrentielle** d'un secteur :
  1. la **rivalité** entre concurrents existants ;
  2. la menace des **nouveaux entrants** ;
  3. la menace des **produits de substitution** ;
  4. le **pouvoir de négociation des clients** ;
  5. le **pouvoir de négociation des fournisseurs**.
- (+ le rôle de l'**État**, parfois ajouté comme 6ᵉ force.)

### Le diagnostic interne
- **Ressources** : humaines, financières, matérielles, **immatérielles** (marque, brevets, données, savoir-faire).
- **Compétences** : savoir combiner ses ressources. **Compétence distinctive (cœur de métier)** : ce que l'entreprise sait faire **mieux que ses concurrents**, difficile à imiter.
- **Chaîne de valeur** (Porter) : découpage de l'entreprise en activités **principales** (logistique, production, vente, service) et de **soutien** (RH, SI, achats) pour repérer où elle crée de la valeur.

### La matrice SWOT

```matrice
Forces (internes, positives) | Faiblesses (internes, négatives)
Opportunités (externes, positives) | Menaces (externes, négatives)
```

> ⚠️ **Forces / faiblesses** = ce qui dépend de **l'entreprise** (interne). **Opportunités / menaces** = ce qui vient de **l'environnement** (externe). Les confondre est l'erreur la plus fréquente.

## 4. Les choix stratégiques

### Les stratégies génériques (Porter)

| Stratégie | Principe | Exemple |
|---|---|---|
| **Domination par les coûts** | produire **moins cher** que les concurrents pour vendre moins cher | offre d'hébergement low-cost |
| **Différenciation** | proposer une offre **perçue comme unique** (qualité, innovation, image, service) pour vendre plus cher | Apple |
| **Focalisation** (concentration) | se concentrer sur un **segment étroit** (niche) par les coûts ou la différenciation | logiciel pour cabinets vétérinaires |

### Les stratégies de développement

| Stratégie | Définition |
|---|---|
| **Spécialisation** | se concentrer sur **un seul métier** |
| **Diversification** | se lancer dans de **nouveaux métiers** (liée ou non à l'activité actuelle) |
| **Intégration verticale** | prendre le contrôle d'une étape **en amont** (fournisseurs) ou **en aval** (distribution) |
| **Intégration horizontale** | se rapprocher de **concurrents** du même métier |
| **Internationalisation** | se développer à l'étranger |
| **Externalisation** | confier une activité à un **prestataire extérieur** (*outsourcing*, ex. : infogérance, cloud) |

### Les modalités de croissance
- **Croissance interne** (organique) : l'entreprise se développe **par ses propres moyens** (investir, recruter). Lente mais maîtrisée.
- **Croissance externe** : **rachat**, **fusion**, **prise de participation** dans d'autres entreprises. Rapide mais coûteuse et risquée (intégration des cultures).
- **Croissance conjointe** (partenariats) : **alliance**, **coentreprise** (*joint-venture*), **franchise**, **sous-traitance**.

### Les stratégies liées au numérique
- **Transformation numérique** : intégration des technologies numériques dans tous les processus.
- **Plateformisation**, vente en ligne, **données** comme actif stratégique, **IA** pour automatiser ou personnaliser, **cloud**.
- **Innovation ouverte** : coopérer avec des start-up, des laboratoires ou des clients pour innover.

## 5. Les structures de l'organisation

| Structure | Principe | Avantage | Limite |
|---|---|---|---|
| **Simple** | tout est centralisé autour du dirigeant | réactivité | dépend d'une seule personne |
| **Fonctionnelle** | découpage par **fonction** (production, commercial, RH…) | spécialisation, économies d'échelle | cloisonnement, lenteur |
| **Divisionnelle** | découpage par **produit, marché ou zone** | adaptation au marché | doublons, coûts |
| **Matricielle** | double rattachement : **fonction + projet/produit** | coopération, souplesse | conflits d'autorité (2 chefs) |
| **Par projet** | équipes temporaires pour un projet | agilité | instabilité |

- **Mintzberg** : les mécanismes de coordination (supervision directe, standardisation, ajustement mutuel) et les configurations d'organisation.
- **Centralisation** (décisions prises au sommet) / **décentralisation** (décisions déléguées aux niveaux inférieurs).
- **Organisation agile** (méthodes Scrum, Kanban) : équipes autonomes, cycles courts, adaptation continue — très utilisée en développement logiciel.

## 6. La gestion des ressources humaines

### La motivation

| Auteur | Idée |
|---|---|
| **Maslow** (1943) | **pyramide des besoins** : physiologiques → sécurité → appartenance → estime → accomplissement |
| **Herzberg** (1959) | **facteurs d'hygiène** (salaire, conditions de travail : évitent l'insatisfaction) ≠ **facteurs moteurs** (reconnaissance, responsabilité, intérêt du travail : motivent vraiment) |
| **Mayo** (1930) | école des **relations humaines** : l'attention portée aux salariés améliore la productivité (effet Hawthorne) |
| **Taylor** (1911) | **organisation scientifique du travail** : division des tâches, salaire au rendement |

### Les styles de direction (Likert)

| Style | Description |
|---|---|
| **Autoritaire** (exploiteur) | le dirigeant décide seul, contrôle strict |
| **Paternaliste** (autoritaire bienveillant) | décide seul mais avec attention aux salariés |
| **Consultatif** | consulte les salariés avant de décider |
| **Participatif** | les salariés participent aux décisions |

### Les outils de la GRH
- **Recrutement**, **formation**, **rémunération** (fixe, variable, avantages), **évaluation** (entretien annuel), **gestion des compétences** (GPEC / GEPP : anticiper les besoins en compétences).
- **Climat social** : indicateurs (taux d'**absentéisme**, **turnover** = taux de rotation du personnel, nombre de conflits).
- **Marque employeur** : image de l'entreprise auprès des candidats et des salariés (important dans l'informatique, secteur en tension).
- **Qualité de vie et des conditions de travail (QVCT)**, télétravail, droit à la déconnexion.

## 7. Calculs utiles en management

| Indicateur | Formule |
|---|---|
| **Taux de variation** | (valeur d'arrivée − valeur de départ) / valeur de départ × 100 |
| **Part de marché** | ventes de l'entreprise / ventes totales du marché × 100 |
| **Taux de marge** | marge / prix de vente HT × 100 (ou / coût d'achat selon l'énoncé) |
| **Taux d'absentéisme** | heures d'absence / heures théoriques travaillées × 100 |
| **Taux de turnover** | ((départs + arrivées) / 2) / effectif moyen × 100 |
| **Seuil de rentabilité** | charges fixes / taux de marge sur coût variable |

## 8. Auteurs à citer

| Auteur | Idée |
|---|---|
| **Frederick Taylor** | organisation scientifique du travail |
| **Henri Fayol** | fonctions du manager (prévoir, organiser, commander, coordonner, contrôler) |
| **Elton Mayo** | relations humaines, effet Hawthorne |
| **Abraham Maslow** | pyramide des besoins |
| **Frederick Herzberg** | facteurs d'hygiène / facteurs moteurs |
| **Rensis Likert** | 4 styles de direction |
| **Herbert Simon** | processus de décision, rationalité limitée |
| **Igor Ansoff** | niveaux de décision, matrice produits / marchés |
| **Michael Porter** | 5 forces, stratégies génériques, chaîne de valeur |
| **Henry Mintzberg** | configurations structurelles, rôles du manager |
| **R. Edward Freeman** | théorie des parties prenantes |
"""

F = []
def card(front, back):
    F.append({"front": front, "back": back.strip()})

card("Quels types d'organisations et quelles finalités ?", r"""
| Organisation | Finalité |
|---|---|
| **Entreprise** | ==lucrative== (profit) |
| **Organisation publique** | ==intérêt général== |
| **Association** | non lucrative |
| **ESS** | utilité sociale, gouvernance démocratique |

**Finalités** : économique, sociale, sociétale.

> 💡 **Objectif** = finalité ==chiffrée et datée==.
""")

card("Parties prenantes et RSE", r"""
| Internes | Externes |
|---|---|
| dirigeants, salariés, actionnaires | clients, fournisseurs, banques, État, riverains |

> ⚠️ Intérêts ==divergents== → le manager arbitre.

**RSE** : intégrer ==volontairement== le social et l'environnement (sobriété numérique, accessibilité, éthique de l'IA).
""")

card("Quels sont les niveaux de décision (Ansoff) ?", r"""
| Décision | Horizon | Qui |
|---|---|---|
| **Stratégique** | ==long terme== | direction générale |
| **Tactique** | moyen terme | managers |
| **Opérationnelle** | ==court terme== | employés |

**Simon** : intelligence → modélisation → choix → évaluation ; ==rationalité limitée==.
""")

card("Comment faire le diagnostic externe ?", r"""
**PESTEL** (macro-environnement) : Politique, Économique, Socioculturel, Technologique, Écologique, Légal.

**5 forces de Porter** :
- rivalité entre concurrents
- nouveaux entrants
- ==produits de substitution==
- pouvoir des **clients**
- pouvoir des **fournisseurs**
""")

card("Comment construire une matrice SWOT ?", r"""
```matrice
Forces (interne +) | Faiblesses (interne −)
Opportunités (externe +) | Menaces (externe −)
```

> ⚠️ **Piège :** forces / faiblesses = ==l'entreprise== ; opportunités / menaces = ==l'environnement==.

**Compétence distinctive** : ce qu'elle fait mieux que les autres, difficile à imiter.
""")

card("Quelles sont les stratégies génériques de Porter ?", r"""
| Stratégie | Idée |
|---|---|
| **Domination par les coûts** | produire ==moins cher== |
| **Différenciation** | offre perçue comme ==unique== → prix plus élevé |
| **Focalisation** | se concentrer sur une ==niche== |

> 💡 Justifie toujours avec un indice du document (prix, qualité, cible…).
""")

card("Quelles stratégies de développement ?", r"""
| Stratégie | Sens |
|---|---|
| **Spécialisation** | un seul métier |
| **Diversification** | nouveaux métiers |
| **Intégration verticale** | contrôler l'==amont ou l'aval== |
| **Intégration horizontale** | se rapprocher de ==concurrents== |
| **Externalisation** | confier à un prestataire (cloud, infogérance) |
""")

card("Croissance interne, externe ou conjointe ?", r"""
| Modalité | Moyen | + / − |
|---|---|---|
| **Interne** | investir, recruter | maîtrisée mais ==lente== |
| **Externe** | ==rachat, fusion== | rapide mais coûteuse, risquée |
| **Conjointe** | alliance, joint-venture, franchise | partage des risques |
""")

card("Quelles structures d'organisation ?", r"""
| Structure | Découpage → limite |
|---|---|
| **Simple** | autour du dirigeant → dépendance |
| **Fonctionnelle** | par ==fonction== → cloisonnement |
| **Divisionnelle** | par ==produit / marché== → doublons |
| **Matricielle** | fonction + projet → ==2 chefs== |
| **Par projet** | équipes temporaires → instabilité |

> 💡 **Agile** (Scrum) : équipes autonomes, cycles courts.
""")

card("Quelles théories de la motivation ?", r"""
| Auteur | Idée |
|---|---|
| **Maslow** | pyramide : physiologique → sécurité → appartenance → estime → ==accomplissement== |
| **Herzberg** | ==hygiène== (salaire) évite l'insatisfaction ; ==moteurs== (reconnaissance) motivent |
| **Mayo** | relations humaines |
| **Taylor** | organisation scientifique du travail |
""")

card("Quels styles de direction (Likert) ?", r"""
```flux
Autoritaire -> Paternaliste -> Consultatif -> Participatif
```

| Style | Décision |
|---|---|
| **Autoritaire** | le chef seul |
| **Paternaliste** | seul, mais bienveillant |
| **Consultatif** | après avoir ==consulté== |
| **Participatif** | ==avec== les salariés |
""")

card("Quels calculs de management connaître ?", r"""
| Indicateur | Formule |
|---|---|
| **Taux de variation** | (arrivée − départ) / départ × 100 |
| **Part de marché** | ventes entreprise / ventes marché × 100 |
| **Absentéisme** | heures d'absence / heures théoriques × 100 |
| **Turnover** | ((départs + arrivées) / 2) / effectif moyen × 100 |
""")

card("Quels auteurs de management citer ?", r"""
| Auteur | Idée |
|---|---|
| **Fayol** | fonctions du manager |
| **Simon** | rationalité limitée |
| **Ansoff** | niveaux de décision |
| **Porter** | 5 forces, stratégies génériques |
| **Mintzberg** | structures |
| **Likert** | styles de direction |
| **Freeman** | parties prenantes |
""")

Q = []
def add(**q):
    q.setdefault("context", "")
    Q.append(q)

add(type="assoc", q="Associe chaque organisation à sa finalité principale.", pairs=[
    {"left": "Une ESN", "right": "Lucrative (réaliser du profit)"},
    {"left": "Un lycée public", "right": "Intérêt général"},
    {"left": "Une association d'aide aux devoirs", "right": "Non lucrative"},
    {"left": "Une coopérative (SCOP)", "right": "Utilité sociale, gouvernance démocratique"}],
    explain="Finalité lucrative, d'intérêt général ou non lucrative : c'est la première chose à identifier.")
add(type="qcm", q="Quelle différence entre une finalité et un objectif ?", choices=["Aucune", "L'objectif est une traduction chiffrée et datée de la finalité", "La finalité est chiffrée, l'objectif non", "L'objectif concerne seulement les salariés"], answer=1,
    explain="Finalité = but général (profit, pérennité) ; objectif = « +10 % de CA en 2027 ».")
add(type="multi", q="Lesquelles sont des parties prenantes externes ?", choices=["Les clients", "Les salariés", "Les fournisseurs", "Les banques", "Les dirigeants"], answers=[0, 2, 3],
    explain="Salariés et dirigeants sont des parties prenantes internes.")
add(type="qcm", context="Une ESN éco-conçoit ses applications pour réduire leur consommation d'énergie et rend ses sites accessibles aux personnes handicapées.",
    q="De quelle démarche s'agit-il ?", choices=["Croissance externe", "Responsabilité sociétale des entreprises (RSE)", "Domination par les coûts", "Externalisation"], answer=1,
    explain="La RSE intègre volontairement des préoccupations sociales et environnementales.")
add(type="assoc", q="Associe chaque décision à son niveau (Ansoff).", pairs=[
    {"left": "Racheter un concurrent", "right": "Stratégique"},
    {"left": "Choisir un nouveau fournisseur de serveurs", "right": "Tactique"},
    {"left": "Planifier les interventions de la semaine", "right": "Opérationnelle"}],
    explain="Stratégique = long terme et engage l'avenir ; opérationnelle = court terme et répétitive.")
add(type="ordre", q="Remets dans l'ordre le processus de décision de Simon.", items=["Intelligence (identifier le problème)", "Modélisation (imaginer des solutions)", "Choix", "Évaluation"],
    explain="Le modèle IMCE de Herbert Simon.")
add(type="qcm", q="Que signifie la « rationalité limitée » (Simon) ?", choices=["Le décideur choisit toujours la meilleure solution", "Le décideur, faute d'information et de temps, retient la première solution satisfaisante", "Les décisions sont prises au hasard", "Seuls les experts décident"], answer=1,
    explain="Le décideur ne peut pas tout connaître : il se contente d'une solution satisfaisante.")
add(type="multi", q="Lesquelles font partie des 5 forces de Porter ?", choices=["Pouvoir de négociation des clients", "Menace des produits de substitution", "Menace des nouveaux entrants", "Taux d'absentéisme", "Pouvoir de négociation des fournisseurs"], answers=[0, 1, 2, 4],
    explain="La 5e force est la rivalité entre concurrents existants. L'absentéisme est un indicateur RH.")
add(type="qcm", context="Une start-up maîtrise une technologie d'IA unique mais manque de fonds ; le marché de l'IA explose, mais de grands groupes arrivent.",
    q="Dans la SWOT, « le marché de l'IA explose » est…", choices=["une force", "une faiblesse", "une opportunité", "une menace"], answer=2,
    explain="C'est un élément externe et favorable : une opportunité. La technologie unique est une force, le manque de fonds une faiblesse, l'arrivée des grands groupes une menace.")
add(type="vf", q="Dans une matrice SWOT, les forces et les faiblesses concernent l'environnement de l'entreprise.", answer=False,
   explain="Faux : forces et faiblesses sont internes ; opportunités et menaces sont externes.")
add(type="trou", q="L'analyse ___ étudie les facteurs politiques, économiques, socioculturels, technologiques, écologiques et légaux.", answers=["PESTEL", "PESTLE", "pestel"],
    explain="PESTEL = diagnostic du macro-environnement.")
add(type="qcm", context="Un éditeur vend un logiciel de gestion très haut de gamme, avec un service client 24 h/24, à un prix supérieur à celui des concurrents.",
    q="Quelle stratégie générique suit-il ?", choices=["Domination par les coûts", "Différenciation", "Focalisation par les coûts", "Intégration verticale"], answer=1,
    explain="Offre perçue comme unique (qualité, service) vendue plus cher : différenciation.")
add(type="qcm", context="Une ESN ne développe que des logiciels pour les cabinets vétérinaires.",
    q="Quelle stratégie illustre ce choix ?", choices=["Diversification", "Focalisation (niche)", "Domination par les coûts", "Intégration horizontale"], answer=1,
    explain="Se concentrer sur un segment étroit du marché : focalisation (ou concentration).")
add(type="assoc", q="Associe chaque situation à la stratégie de développement.", pairs=[
    {"left": "Un fabricant de PC rachète un fabricant de puces", "right": "Intégration verticale amont"},
    {"left": "Une ESN rachète une ESN concurrente", "right": "Intégration horizontale"},
    {"left": "Une entreprise confie sa paie à un prestataire", "right": "Externalisation"},
    {"left": "Un éditeur de logiciels se lance dans la vente de matériel", "right": "Diversification"}],
    explain="Amont = fournisseurs ; horizontal = concurrents ; externaliser = confier à l'extérieur.")
add(type="qcm", q="Quel est le principal avantage de la croissance externe ?", choices=["Elle est peu coûteuse", "Elle est rapide", "Elle est sans risque", "Elle préserve la culture d'entreprise"], answer=1,
    explain="Racheter une entreprise permet de grandir vite, mais c'est coûteux et l'intégration des équipes est risquée.")
add(type="qcm", q="Dans quelle structure un salarié a-t-il deux supérieurs (un par fonction, un par projet) ?", choices=["Fonctionnelle", "Divisionnelle", "Matricielle", "Simple"], answer=2,
    explain="La structure matricielle croise fonctions et projets : souple, mais source de conflits d'autorité.")
add(type="qcm", q="Une structure découpée par grandes fonctions (production, commercial, RH, finance) est…", choices=["divisionnelle", "fonctionnelle", "matricielle", "par projet"], answer=1,
    explain="Fonctionnelle : spécialisation, mais risque de cloisonnement entre services.")
add(type="ordre", q="Remets les besoins de la pyramide de Maslow dans l'ordre, de la base au sommet.", items=["Physiologiques", "Sécurité", "Appartenance", "Estime", "Accomplissement"],
    explain="On satisfait d'abord les besoins de base avant de rechercher l'estime et l'accomplissement de soi.")
add(type="qcm", context="Une entreprise augmente les salaires, mais les salariés restent démotivés ; ils réclament plus de reconnaissance et de responsabilités.",
    q="Quel auteur permet d'expliquer cette situation ?", choices=["Taylor", "Herzberg", "Porter", "Ansoff"], answer=1,
    explain="Herzberg : le salaire est un facteur d'hygiène (il évite l'insatisfaction), la reconnaissance et les responsabilités sont des facteurs moteurs.")
add(type="qcm", context="Avant de choisir le nouvel outil de gestion de projet, la directrice demande l'avis de l'équipe, puis décide seule.",
    q="Quel style de direction (Likert) ?", choices=["Autoritaire", "Paternaliste", "Consultatif", "Participatif"], answer=2,
    explain="Elle consulte, mais garde la décision : style consultatif. Participatif = les salariés décident avec elle.")
add(type="trou", q="Le taux de rotation du personnel (départs et arrivées) s'appelle le taux de ___.", answers=["turnover", "turn-over", "rotation"],
    explain="Turnover élevé = indicateur d'un climat social dégradé ou d'un marché tendu.")
add(type="qcm", context="Une entreprise a réalisé 2 M€ de ventes sur un marché total de 25 M€.",
    q="Quelle est sa part de marché ?", choices=["2 %", "8 %", "12,5 %", "25 %"], answer=1,
    explain="2 / 25 × 100 = 8 %.")
add(type="qcm", context="Le chiffre d'affaires passe de 400 000 € à 460 000 €.",
    q="Quel est le taux de variation ?", choices=["+ 6 %", "+ 13 %", "+ 15 %", "+ 60 %"], answer=2,
    explain="(460 000 − 400 000) / 400 000 × 100 = + 15 %.")
add(type="assoc", q="Associe chaque auteur à son apport.", pairs=[
    {"left": "Fayol", "right": "Fonctions du manager"},
    {"left": "Porter", "right": "5 forces de la concurrence"},
    {"left": "Mintzberg", "right": "Configurations structurelles"},
    {"left": "Freeman", "right": "Théorie des parties prenantes"}],
    explain="Citer l'auteur adapté à la question valorise la réponse.")

data = {"title": TITLE, "subject": SUBJECT, "course": COURSE.strip(), "flashcards": F, "quiz": Q}
out = os.path.join(os.path.dirname(__file__), "..", "..", "data", "cejm-management.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
types = {}
for q in Q:
    types[q["type"]] = types.get(q["type"], 0) + 1
print(f"{len(F)} flashcards, {len(Q)} questions {types}")
