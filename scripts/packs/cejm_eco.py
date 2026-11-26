#!/usr/bin/env python3
# Source du cours prêt à l'emploi « CEJM — Économie » → data/cejm-eco.json
# Usage : python3 scripts/packs/cejm_eco.py
import json, os

TITLE = "CEJM — Économie"
SUBJECT = "CEJM"

COURSE = r"""
## 0. Méthode : répondre à une question d'économie

- **Définir** les notions de la question (une définition précise rapporte des points).
- **Expliquer un mécanisme** avec des enchaînements logiques : « … entraîne… donc… ».
- **S'appuyer sur le document** du sujet (chiffres, exemples) et sur **un auteur** si possible.
- **Nuancer** : avantages / limites.

```flux
Définition -> Mécanisme -> Exemple tiré du document -> Nuance
```

> 💡 Lire un pourcentage : « **en 2025, le taux de chômage était de 7,5 %** » ; une évolution : « **a augmenté de 3 points** » (pour des taux) ou « **a augmenté de 3 %** » (pour des valeurs).

## 1. Les agents économiques et leurs relations

| Agent | Fonction principale | Ressources |
|---|---|---|
| **Ménages** | **consommer** | revenus du travail, du patrimoine, prestations sociales |
| **Entreprises** (sociétés non financières) | **produire** des biens et services marchands | vente de la production |
| **Administrations publiques** (État, collectivités, Sécurité sociale) | produire des **services non marchands**, **redistribuer** | impôts, cotisations sociales |
| **Banques et assurances** (sociétés financières) | **financer**, assurer | intérêts, primes |
| **Reste du monde** | échanger avec l'économie nationale | importations, exportations |

- **Circuit économique** : représentation des flux (réels et monétaires) entre les agents.
- **Valeur ajoutée (VA)** = **chiffre d'affaires − consommations intermédiaires**. Elle mesure la richesse **réellement créée** par une entreprise.
- **Partage de la VA** : salaires (salariés), impôts (État), cotisations (organismes sociaux), intérêts (prêteurs), dividendes (actionnaires), autofinancement (entreprise).
- **PIB** (produit intérieur brut) = **somme des valeurs ajoutées** produites sur le territoire en un an. **Croissance économique** = augmentation **durable** du PIB réel (corrigé de l'inflation).

## 2. Le financement de l'économie

| Mode | Principe | Exemple |
|---|---|---|
| **Autofinancement** | l'entreprise utilise ses propres ressources (bénéfices non distribués) | indépendance, mais limité |
| **Financement direct** (désintermédié) | l'entreprise se finance **sur les marchés financiers** | émission d'**actions** (capital) ou d'**obligations** (emprunt) |
| **Financement indirect** (intermédié) | un **intermédiaire** (banque) prête | **crédit bancaire** |
| **Financement participatif** | des particuliers financent via une plateforme | *crowdfunding* |

- **Capacité de financement** : épargne > investissement (en général les ménages). **Besoin de financement** : investissement > épargne (en général les entreprises et l'État).
- **Action** : titre de propriété d'une partie du capital, rapporte un **dividende** (variable). **Obligation** : titre de créance (prêt), rapporte un **intérêt** (souvent fixe).
- Start-up : **business angels**, **capital-risque** (*venture capital*), levées de fonds.

## 3. Le marché et la concurrence

### Le fonctionnement du marché
- **Marché** : lieu (physique ou virtuel) de rencontre entre l'**offre** et la **demande**, qui détermine un **prix** et une **quantité** échangée.
- **Loi de l'offre et de la demande** : quand le prix **monte**, la demande **baisse** et l'offre **augmente** ; le **prix d'équilibre** égalise les deux.
- **Main invisible** (Adam Smith, 1776) : la recherche de l'intérêt individuel conduit, par le marché, à l'intérêt général.

### Les structures de marché

| Structure | Offreurs | Exemple |
|---|---|---|
| **Concurrence pure et parfaite** | très nombreux, produit identique | modèle théorique (marchés agricoles proches) |
| **Concurrence monopolistique** | nombreux, produits **différenciés** | restaurants, applis |
| **Oligopole** | **quelques** offreurs | opérateurs télécom, constructeurs de smartphones |
| **Monopole** | **un seul** offreur | réseau ferré, certaines plateformes en situation dominante |

- Les 5 conditions de la **concurrence pure et parfaite** : **atomicité** (beaucoup d'acteurs), **homogénéité** des produits, **libre entrée** sur le marché, **transparence** de l'information, **libre circulation** des facteurs de production.
- **Pouvoir de marché** : capacité d'une entreprise à fixer ses prix au-dessus du prix concurrentiel.

## 4. Les défaillances du marché et la régulation

### Les défaillances du marché
Le marché ne conduit pas toujours à une situation optimale :

| Défaillance | Explication | Exemple |
|---|---|---|
| **Externalités négatives** | une activité nuit à des tiers **sans compensation** | pollution d'un data center |
| **Externalités positives** | une activité profite à des tiers **sans paiement** | formation, logiciel libre, recherche |
| **Biens communs** | rivaux mais non excluables → surexploitation | ressources halieutiques, bande passante partagée |
| **Biens collectifs (publics)** | **non rivaux et non excluables** → personne ne veut payer (passager clandestin) | éclairage public, défense nationale |
| **Asymétrie d'information** | une partie en sait plus que l'autre | vendeur de voiture d'occasion, assurance |
| **Pouvoir de marché** | monopole, entente | prix trop élevés |

### La régulation par l'État
- **Fonctions de l'État** (Musgrave) : **allocation** des ressources (produire les biens collectifs), **redistribution** des revenus (impôts, prestations), **stabilisation** de l'activité (croissance, emploi, prix).
- **Politique budgétaire** (État) : jouer sur les **dépenses publiques** et les **impôts** pour relancer ou freiner l'activité. **Keynes** : en période de crise, l'État doit relancer la demande, quitte à créer un **déficit**.
- **Politique monétaire** (en zone euro, la **Banque centrale européenne**) : agir sur les **taux d'intérêt directeurs** et la quantité de monnaie. Objectif principal : **stabilité des prix** (inflation proche de **2 %**).
  - **Hausse des taux** → crédit plus cher → moins de demande → **baisse de l'inflation**.
  - **Baisse des taux** → crédit moins cher → plus d'investissement et de consommation → **relance**.
- **Inflation** : hausse **générale et durable** des prix (mesurée par l'indice des prix à la consommation). **Déflation** : baisse durable.
- **Politique de la concurrence** : interdire les ententes et les abus, contrôler les concentrations.
- **Taxer les externalités** : principe **pollueur-payeur**, taxe carbone, quotas d'émission.

## 5. La croissance, l'innovation et le numérique

### La croissance
- **Facteurs de production** : **travail** et **capital**. La croissance vient de plus de facteurs (croissance **extensive**) ou d'une **meilleure productivité** (croissance **intensive**), souvent grâce au **progrès technique**.
- **Productivité** = production / quantité de facteur utilisée (ex. : production par heure travaillée).
- **Innovation** (Schumpeter) : de **produit**, de **procédé**, d'**organisation**, de **commercialisation**. L'innovation provoque une **destruction créatrice** : de nouvelles activités remplacent les anciennes.
- **Croissance soutenable** : répondre aux besoins présents sans compromettre ceux des générations futures (développement durable).

### L'économie numérique
- **Effets de réseau** : la valeur d'un service **augmente avec le nombre d'utilisateurs** (réseaux sociaux, messageries). Conséquence : « **le gagnant rafle tout** » (*winner takes all*) et tendance au **monopole**.
- **Plateforme** : intermédiaire qui met en relation plusieurs groupes d'utilisateurs (**marché biface** : vendeurs / acheteurs, conducteurs / passagers).
- **Gratuité** : le service est gratuit pour un côté du marché et financé par l'autre (publicité) — « si c'est gratuit, c'est toi le produit » : la **donnée** est la ressource.
- **Coût marginal quasi nul** : produire une copie de plus d'un logiciel ne coûte presque rien → économies d'échelle très fortes.
- **Économie collaborative** (partage entre particuliers) et **ubérisation** (plateformes qui concurrencent des professions établies avec des travailleurs indépendants).
- **Fracture numérique** : inégalités d'accès ou d'usage du numérique.
- **Régulation** : le **DMA** impose des obligations aux « contrôleurs d'accès » (très grandes plateformes) ; le **DSA** encadre les contenus en ligne.

## 6. Le marché du travail et l'emploi

- **Marché du travail** : rencontre entre l'**offre de travail** (les **ménages**, qui offrent leur force de travail) et la **demande de travail** (les **entreprises**, qui recrutent). Le prix est le **salaire**.
- **Population active** = actifs occupés + **chômeurs**.
- **Chômeur** (au sens du BIT) : personne **sans emploi**, **disponible** rapidement et qui **recherche activement** un emploi.
- **Taux de chômage** = chômeurs / population active × 100.

| Type de chômage | Cause |
|---|---|
| **Conjoncturel** | ralentissement de l'activité, crise (demande insuffisante, Keynes) |
| **Structurel** | inadéquation entre les qualifications demandées et offertes, rigidités |
| **Frictionnel** | temps de recherche entre deux emplois |
| **Technologique** | remplacement du travail par des machines (automatisation, IA) |

- **Flexibilité** du travail : quantitative (CDD, intérim, horaires), qualitative ou **fonctionnelle** (polyvalence), **salariale**.
- **Nouvelles formes d'emploi** : travailleurs des plateformes, **télétravail**, **freelance**, multiactivité.
- Effets de l'**IA** sur l'emploi : suppression de certaines tâches, création de nouveaux métiers, besoin de **formation** tout au long de la vie.

## 7. La mondialisation et l'entreprise

- **Mondialisation** : intensification des échanges de biens, services, capitaux, informations et personnes à l'échelle mondiale.
- **Firme multinationale (FMN)** : entreprise implantée dans plusieurs pays via des filiales.
- **Division internationale du processus productif (DIPP)** : chaque étape de la fabrication est faite dans le pays le plus avantageux (smartphone conçu aux États-Unis, assemblé en Asie).
- **Délocalisation** (transférer une production à l'étranger) / **relocalisation** (la rapatrier).
- **Libre-échange** (suppression des barrières) vs **protectionnisme** (droits de douane, quotas, normes).
- **Avantage comparatif** (Ricardo) : chaque pays a intérêt à se spécialiser dans la production où il est **relativement** le plus efficace.
- **Souveraineté numérique** : dépendance de l'Europe vis-à-vis des clouds et des puces étrangers ; enjeux de cybersécurité.

## 8. Auteurs à citer

| Auteur | Idée |
|---|---|
| **Adam Smith** (1776) | main invisible, division du travail |
| **David Ricardo** (1817) | avantages comparatifs, libre-échange |
| **John Maynard Keynes** (1936) | l'État doit relancer la demande en période de crise |
| **Joseph Schumpeter** (1942) | innovation, **destruction créatrice**, rôle de l'entrepreneur |
| **Richard Musgrave** | 3 fonctions de l'État : allocation, redistribution, stabilisation |
| **George Akerlof** (1970) | asymétrie d'information (« marché des tacots ») |
| **Jean Tirole** (prix Nobel 2014) | régulation des marchés et des plateformes numériques |
"""

F = []
def card(front, back):
    F.append({"front": front, "back": back.strip()})

card("Les agents économiques et leurs fonctions", r"""
| Agent | Fonction |
|---|---|
| **Ménages** | ==consommer== |
| **Entreprises** | ==produire== |
| **Administrations** | services non marchands, redistribuer |
| **Banques** | financer |
| **Reste du monde** | échanger |

> 💡 Les relations entre agents forment le **circuit économique**.
""")

card("Valeur ajoutée et PIB", r"""
**VA** = ==chiffre d'affaires − consommations intermédiaires==

**Partage de la VA :** salaires, impôts, cotisations, intérêts, dividendes, autofinancement.

**PIB** = ==somme des VA== produites sur le territoire en 1 an.

> 📌 **Croissance** = hausse **durable** du PIB réel (hors inflation).
""")

card("Comment une entreprise se finance-t-elle ?", r"""
| Mode | Exemple |
|---|---|
| **Autofinancement** | bénéfices mis en réserve |
| **Direct** (marchés) | ==actions== (capital), ==obligations== (emprunt) |
| **Indirect** (intermédié) | ==crédit bancaire== |
| **Participatif** | crowdfunding |

> 💡 **Action** → dividende variable. **Obligation** → intérêt fixe.
""")

card("Comment fonctionne un marché ?", r"""
```flux
Offre + Demande -> Prix d'équilibre -> Quantité échangée
```

- Prix ↑ → demande ↓, offre ↑
- **Main invisible** (==Smith==)

| Structure | Offreurs |
|---|---|
| Concurrence parfaite | très nombreux |
| Monopolistique | nombreux, produits différenciés |
| **Oligopole** | ==quelques-uns== |
| **Monopole** | ==un seul== |
""")

card("Les 5 conditions de la concurrence pure et parfaite", r"""
| Condition | Sens |
|---|---|
| **Atomicité** | beaucoup d'offreurs et de demandeurs |
| **Homogénéité** | produits identiques |
| **Libre entrée** | pas de barrière |
| **Transparence** | information parfaite |
| **Mobilité des facteurs** | travail et capital circulent |

> ⚠️ C'est un ==modèle théorique== : rarement réalisé.
""")

card("Quelles sont les défaillances du marché ?", r"""
| Défaillance | Exemple |
|---|---|
| **Externalité négative** | pollution d'un data center |
| **Externalité positive** | recherche, logiciel libre |
| **Bien collectif** (non rival, non excluable) | éclairage public |
| **Asymétrie d'information** | voiture d'occasion (==Akerlof==) |
| **Pouvoir de marché** | monopole |

> 📌 Elles justifient l'==intervention de l'État==.
""")

card("Quelles sont les fonctions de l'État ?", r"""
**Musgrave :**

| Fonction | Outil |
|---|---|
| **Allocation** | produire biens collectifs |
| **Redistribution** | impôts, prestations |
| **Stabilisation** | politiques budgétaire et monétaire |

> 💡 **Keynes** : en crise, l'État ==relance la demande==.
""")

card("Politique budgétaire ou monétaire ?", r"""
| | Budgétaire | Monétaire |
|---|---|---|
| **Qui** | État | ==BCE== (zone euro) |
| **Outils** | dépenses, impôts | ==taux directeurs== |
| **Objectif** | croissance, emploi | ==stabilité des prix== (≈ 2 %) |

```flux
Taux ↑ -> Crédit plus cher -> Demande ↓ -> Inflation ↓
```
""")

card("Croissance et innovation", r"""
| Croissance | Source |
|---|---|
| **Extensive** | plus de travail, plus de capital |
| **Intensive** | ==productivité== (progrès technique) |

**Schumpeter** : innovation de produit, procédé, organisation, commercialisation → ==destruction créatrice==.

> 💡 **Productivité** = production / facteur utilisé.
""")

card("Économie numérique : notions clés", r"""
| Notion | Sens |
|---|---|
| **Effet de réseau** | plus d'utilisateurs = plus de valeur |
| **Marché biface** | la plateforme relie 2 groupes |
| **Gratuité** | financée par la pub et les ==données== |
| **Coût marginal ≈ 0** | une copie de plus ne coûte rien |
| **Ubérisation** | plateformes + indépendants |

> ⚠️ Effets de réseau → ==le gagnant rafle tout== → monopoles (régulés par le **DMA**).
""")

card("Marché du travail et chômage", r"""
| | Qui |
|---|---|
| **Offre de travail** | ==ménages== |
| **Demande de travail** | ==entreprises== |

**Chômeur (BIT)** : sans emploi + disponible + cherche activement.

| Chômage | Cause |
|---|---|
| **Conjoncturel** | crise |
| **Structurel** | qualifications inadaptées |
| **Frictionnel** | transition entre 2 emplois |
| **Technologique** | automatisation, IA |
""")

card("Mondialisation : l'essentiel", r"""
- **FMN** : entreprise avec filiales dans plusieurs pays
- **DIPP** : chaque étape dans le pays le plus avantageux
- **Délocalisation** ↔ **relocalisation**

| Libre-échange | Protectionnisme |
|---|---|
| pas de barrières | droits de douane, quotas, normes |

> 💡 **Ricardo** : se spécialiser selon ses ==avantages comparatifs==.
""")

card("Quels auteurs d'économie citer ?", r"""
| Auteur | Idée |
|---|---|
| **Smith** | main invisible |
| **Ricardo** | avantages comparatifs |
| **Keynes** | relance par l'État |
| **Schumpeter** | destruction créatrice |
| **Musgrave** | 3 fonctions de l'État |
| **Akerlof** | asymétrie d'information |
| **Tirole** | régulation des plateformes |
""")

Q = []
def add(**q):
    q.setdefault("context", "")
    Q.append(q)

add(type="assoc", q="Associe chaque agent économique à sa fonction principale.", pairs=[
    {"left": "Ménages", "right": "Consommer"},
    {"left": "Entreprises", "right": "Produire des biens et services marchands"},
    {"left": "Administrations publiques", "right": "Produire des services non marchands et redistribuer"},
    {"left": "Banques", "right": "Financer l'économie"}],
    explain="Chaque agent a une fonction principale ; leurs relations forment le circuit économique.")
add(type="qcm", context="Une ESN réalise 500 000 € de chiffre d'affaires. Elle a acheté pour 120 000 € de licences, d'énergie et de services.",
    q="Quelle est sa valeur ajoutée ?", choices=["620 000 €", "380 000 €", "500 000 €", "120 000 €"], answer=1,
    explain="VA = CA − consommations intermédiaires = 500 000 − 120 000 = 380 000 €.")
add(type="trou", q="Le PIB est la somme des ___ ajoutées produites sur le territoire pendant une année.", answers=["valeurs", "valeur"],
    explain="PIB = somme des valeurs ajoutées. Sa hausse durable est la croissance économique.")
add(type="qcm", q="Une entreprise émet des obligations. Il s'agit…", choices=["d'un financement indirect", "d'un financement direct par emprunt sur les marchés", "d'une augmentation de capital", "d'autofinancement"], answer=1,
    explain="L'obligation est un titre de créance émis sur le marché financier : c'est un financement direct par emprunt.")
add(type="assoc", q="Associe chaque mode de financement à un exemple.", pairs=[
    {"left": "Autofinancement", "right": "Réinvestir ses bénéfices"},
    {"left": "Financement indirect", "right": "Emprunt auprès d'une banque"},
    {"left": "Financement direct", "right": "Émission d'actions"},
    {"left": "Financement participatif", "right": "Campagne de crowdfunding"}],
    explain="Direct = sur les marchés financiers ; indirect = par un intermédiaire (banque).")
add(type="qcm", q="Quand le prix d'un bien augmente, en général…", choices=["la demande augmente et l'offre baisse", "la demande baisse et l'offre augmente", "les deux augmentent", "rien ne change"], answer=1,
    explain="Loi de l'offre et de la demande : un prix plus élevé décourage les acheteurs et attire les vendeurs.")
add(type="qcm", q="Un marché avec seulement quelques offreurs (ex. : opérateurs mobiles) est…", choices=["un monopole", "un oligopole", "une concurrence pure et parfaite", "un monopsone"], answer=1,
    explain="Oligopole = quelques offreurs face à de nombreux demandeurs. Monopole = un seul offreur.")
add(type="multi", q="Quelles sont des conditions de la concurrence pure et parfaite ?", choices=["Atomicité", "Homogénéité des produits", "Transparence de l'information", "Présence d'un leader", "Libre entrée sur le marché"], answers=[0, 1, 2, 4],
    explain="Les 5 conditions : atomicité, homogénéité, libre entrée, transparence, mobilité des facteurs.")
add(type="qcm", context="Un data center rejette de la chaleur et consomme beaucoup d'eau, ce qui gêne les riverains sans qu'ils soient indemnisés.",
    q="De quelle défaillance du marché s'agit-il ?", choices=["Externalité positive", "Externalité négative", "Bien collectif", "Asymétrie d'information"], answer=1,
    explain="Une activité nuit à des tiers sans compensation : externalité négative. Réponse possible : taxe, norme (principe pollueur-payeur).")
add(type="qcm", q="Un bien non rival et non excluable (ex. : éclairage public) est…", choices=["un bien commun", "un bien collectif (public)", "un bien privé", "un bien de luxe"], answer=1,
    explain="Personne ne peut être exclu et l'usage de l'un ne prive pas l'autre : personne ne veut payer (passager clandestin), donc l'État le produit.")
add(type="qcm", context="Sur un site d'annonces, le vendeur d'un ordinateur d'occasion connaît ses défauts, l'acheteur non.",
    q="Quel problème économique illustre cette situation ?", choices=["Effet de réseau", "Asymétrie d'information", "Externalité positive", "Monopole"], answer=1,
    explain="Akerlof (« le marché des tacots ») : l'une des parties en sait plus que l'autre, ce qui fausse l'échange.")
add(type="assoc", q="Associe chaque fonction de l'État (Musgrave) à un exemple.", pairs=[
    {"left": "Allocation", "right": "Financer l'éclairage public"},
    {"left": "Redistribution", "right": "Verser des prestations sociales"},
    {"left": "Stabilisation", "right": "Relancer l'économie en période de crise"}],
    explain="Allocation des ressources, redistribution des revenus, stabilisation de l'activité.")
add(type="qcm", q="Qui mène la politique monétaire en zone euro ?", choices=["Le gouvernement français", "La Banque centrale européenne", "La Commission européenne", "La Banque de France seule"], answer=1,
    explain="La BCE fixe les taux directeurs ; son objectif principal est la stabilité des prix (inflation proche de 2 %).")
add(type="ordre", q="Remets dans l'ordre l'effet d'une hausse des taux directeurs.", items=["La BCE augmente ses taux directeurs", "Le crédit devient plus cher", "Ménages et entreprises empruntent moins", "La demande ralentit", "L'inflation baisse"],
    explain="C'est la transmission de la politique monétaire : on freine la demande pour freiner les prix.")
add(type="qcm", q="Selon Keynes, que doit faire l'État en période de crise ?", choices=["Réduire ses dépenses pour équilibrer le budget", "Relancer la demande, quitte à créer un déficit", "Laisser faire le marché", "Augmenter fortement les impôts"], answer=1,
    explain="Keynes : la demande est insuffisante en crise ; l'État doit la soutenir par la politique budgétaire.")
add(type="vf", q="L'inflation est une hausse générale et durable des prix.", answer=True,
   explain="Vrai. Une hausse ponctuelle d'un seul prix n'est pas de l'inflation.")
add(type="qcm", q="Que désigne la « destruction créatrice » de Schumpeter ?", choices=["La destruction d'emplois par l'État", "Le remplacement d'activités anciennes par de nouvelles grâce à l'innovation", "La faillite des entreprises mal gérées", "Les crises financières"], answer=1,
    explain="Les innovations font disparaître des activités (ex. : vidéoclubs) et en créent d'autres (ex. : streaming).")
add(type="qcm", context="Plus il y a d'utilisateurs sur une messagerie, plus elle devient utile pour chacun.",
    q="Comment s'appelle ce phénomène ?", choices=["Économie d'échelle", "Effet de réseau", "Externalité négative", "Destruction créatrice"], answer=1,
    explain="L'effet de réseau pousse à la concentration : le gagnant rafle tout.")
add(type="qcm", q="Un réseau social gratuit pour les utilisateurs est financé par les annonceurs. C'est un exemple de…", choices=["marché biface", "monopsone", "bien collectif", "protectionnisme"], answer=0,
    explain="La plateforme sert deux groupes : utilisateurs (gratuit) et annonceurs (payant), grâce aux données collectées.")
add(type="vf", q="Produire une copie supplémentaire d'un logiciel coûte presque rien : son coût marginal est quasi nul.", answer=True,
   explain="Vrai : c'est pourquoi les économies d'échelle sont très fortes dans le numérique.")
add(type="multi", q="Que faut-il pour être chômeur au sens du BIT ?", choices=["Être sans emploi", "Être disponible rapidement", "Rechercher activement un emploi", "Être inscrit à France Travail", "Avoir déjà travaillé"], answers=[0, 1, 2],
    explain="Les trois critères du BIT. L'inscription à France Travail n'est pas nécessaire.")
add(type="assoc", q="Associe chaque type de chômage à sa cause.", pairs=[
    {"left": "Conjoncturel", "right": "Ralentissement de l'activité"},
    {"left": "Structurel", "right": "Qualifications inadaptées"},
    {"left": "Frictionnel", "right": "Temps de recherche entre deux emplois"},
    {"left": "Technologique", "right": "Automatisation des tâches"}],
    explain="Identifier le type de chômage permet de proposer la bonne politique (relance, formation…).")
add(type="trou", q="Taux de chômage = nombre de chômeurs / population ___ × 100.", answers=["active"],
    explain="Population active = actifs occupés + chômeurs.")
add(type="qcm", q="Sur le marché du travail, qui offre du travail ?", choices=["Les entreprises", "Les ménages", "L'État uniquement", "Les banques"], answer=1,
    explain="Les ménages offrent leur force de travail ; les entreprises la demandent (elles recrutent).")
add(type="qcm", context="Un smartphone est conçu en Californie, ses puces sont fabriquées à Taïwan et il est assemblé en Chine.",
    q="Quelle notion illustre cet exemple ?", choices=["Protectionnisme", "Division internationale du processus productif", "Relocalisation", "Autofinancement"], answer=1,
    explain="La DIPP répartit les étapes de production entre les pays selon leurs avantages.")
add(type="assoc", q="Associe chaque auteur à son idée.", pairs=[
    {"left": "Adam Smith", "right": "Main invisible"},
    {"left": "David Ricardo", "right": "Avantages comparatifs"},
    {"left": "John Maynard Keynes", "right": "Relance par l'État"},
    {"left": "Joseph Schumpeter", "right": "Destruction créatrice"}],
    explain="Citer un auteur à bon escient valorise une réponse.")

data = {"title": TITLE, "subject": SUBJECT, "course": COURSE.strip(), "flashcards": F, "quiz": Q}
out = os.path.join(os.path.dirname(__file__), "..", "..", "data", "cejm-eco.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
types = {}
for q in Q:
    types[q["type"]] = types.get(q["type"], 0) + 1
print(f"{len(F)} flashcards, {len(Q)} questions {types}")
