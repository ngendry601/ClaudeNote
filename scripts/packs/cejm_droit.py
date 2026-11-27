#!/usr/bin/env python3
# Source du cours prêt à l'emploi « CEJM — Droit » → data/cejm-droit.json
# Usage : python3 scripts/packs/cejm_droit.py
import json, os

TITLE = "CEJM — Droit"
SUBJECT = "CEJM"

COURSE = r"""
## 0. Méthode : répondre à une question juridique (cas pratique)

À l'écrit, presque toutes les questions de droit se traitent avec le **syllogisme juridique**, en 4 temps :

```flux
1. Faits qualifiés -> 2. Problème juridique -> 3. Règles de droit -> 4. Application + conclusion
```

| Étape | Ce qu'il faut écrire | Exemple |
|---|---|---|
| **Faits** | les faits utiles, **traduits en mots juridiques** | « M. Durand (salarié) a été filmé à son poste sans en être informé (cybersurveillance)… » |
| **Problème juridique** | une **question** générale, sans les noms | « Un employeur peut-il utiliser une preuve obtenue par un dispositif de surveillance non porté à la connaissance du salarié ? » |
| **Règles** | les articles, principes, jurisprudences du cours | « Selon l'art. L1222-4 du Code du travail, aucune information concernant personnellement un salarié ne peut être collectée par un dispositif qui n'a pas été porté préalablement à sa connaissance… » |
| **Application + conclusion** | on applique **chaque** condition aux faits, puis on **répond** à la question | « En l'espèce, M. Durand n'a pas été informé… Donc la preuve est en principe irrecevable. » |

> 📌 Toujours conclure par une **réponse claire** (oui / non / dans quelles conditions). Une réponse sans règle de droit ou une règle sans application = points perdus.

> 💡 Mots utiles : « en l'espèce » (dans ce cas précis), « en effet », « or », « donc », « par conséquent », « il convient de… ».

## 1. Le droit et ses sources

### Qu'est-ce que le droit ?
- **Règle de droit** : règle de conduite **générale** (s'applique à tous), **abstraite**, **obligatoire** et **sanctionnée** par l'autorité publique (c'est ce qui la distingue de la morale ou de la politesse).
- **Droit objectif** : l'ensemble des règles. **Droits subjectifs** : les prérogatives d'une personne (droit de propriété, droit à l'image…).
- **Droit public** (relations avec l'État : droit constitutionnel, administratif, fiscal) / **droit privé** (relations entre particuliers et entreprises : droit civil, commercial, du travail).

### La hiérarchie des normes (pyramide de Kelsen)

```arbre
Bloc de constitutionnalité (Constitution 1958, DDHC 1789, Préambule 1946, Charte de l'environnement)
  Traités internationaux et droit de l'Union européenne (règlements, directives)
    Lois (Parlement) et ordonnances
      Règlements (décrets, arrêtés)
        Contrats, conventions et accords collectifs
```

- Une norme **inférieure** doit respecter les normes **supérieures**.
- **Règlement européen** : s'applique directement dans tous les États (ex. : RGPD). **Directive** : fixe un objectif, chaque État la **transpose** dans sa loi.
- Contrôle : le **Conseil constitutionnel** vérifie que les lois respectent la Constitution (y compris par une **QPC**, question prioritaire de constitutionnalité, posée lors d'un procès).

### Les autres sources
- **Jurisprudence** : l'ensemble des décisions des juges, surtout de la **Cour de cassation** et du **Conseil d'État** ; elle interprète et complète la loi.
- **Doctrine** : les écrits des professeurs de droit (commentaires).
- **Usages et coutumes** : pratiques répétées et considérées comme obligatoires (fréquent en droit commercial).

## 2. L'organisation judiciaire et la preuve

### Les juridictions

| | 1ʳᵉ instance | Appel | Cassation |
|---|---|---|---|
| **Ordre judiciaire civil** | **tribunal judiciaire** (litiges civils), **tribunal de commerce** (entre commerçants / sociétés), **conseil de prud'hommes** (contrat de travail) | **cour d'appel** | **Cour de cassation** |
| **Ordre judiciaire pénal** | tribunal de police (contraventions), **tribunal correctionnel** (délits), cour d'assises / cour criminelle (crimes) | cour d'appel / cour d'assises d'appel | **Cour de cassation** |
| **Ordre administratif** | **tribunal administratif** (litiges avec l'administration) | **cour administrative d'appel** | **Conseil d'État** |

- La cour d'appel **rejuge l'affaire** (faits + droit). La **Cour de cassation ne rejuge pas les faits** : elle vérifie seulement que le droit a été **bien appliqué** ; si non, elle **casse** et renvoie devant une autre cour d'appel.
- Modes amiables de règlement des litiges : **négociation**, **médiation**, **conciliation**, **arbitrage** (juge privé choisi par les parties).

### La preuve
- **Charge de la preuve** : c'est à **celui qui réclame** l'exécution d'une obligation de la prouver (art. 1353 C. civ.).
- **Fait juridique** (événement involontaire : accident, dommage) → preuve **libre** (témoins, photos, courriels…).
- **Acte juridique** (manifestation de volonté : contrat) → **écrit obligatoire au-delà de 1 500 €** (art. 1359 C. civ.).
- L'**écrit électronique** a la même valeur que l'écrit papier (art. 1366), si on peut identifier son auteur et garantir son intégrité ; la **signature électronique** vaut signature manuscrite (art. 1367).
- Preuve déloyale : depuis 2023, la Cour de cassation admet qu'une preuve obtenue de façon illicite ou déloyale peut être retenue si elle est **indispensable** au droit à la preuve et **proportionnée** au but recherché (Ass. plén., 22 déc. 2023).

## 3. Les personnes et le patrimoine

- **Personnalité juridique** : aptitude à être **titulaire de droits et d'obligations**.
  - **Personne physique** : de la **naissance** (vivant et viable) au **décès**.
  - **Personne morale** : groupement doté de la personnalité juridique (société, association, État…) ; une société l'acquiert à son **immatriculation au RCS**.
- **Attributs** d'une personne : nom (dénomination sociale), domicile (siège social), nationalité, **patrimoine**, capacité.
- **Patrimoine** : ensemble des biens (actif) et des dettes (passif) d'une personne. Il est le **gage des créanciers**.
- **Capacité juridique** : aptitude à exercer soi-même ses droits. Sont **incapables** (protégés) : les mineurs non émancipés, les majeurs sous tutelle ou curatelle.
- **Droits extrapatrimoniaux** (hors commerce, non évaluables en argent) : droit à l'image, au respect de la vie privée, au nom.

## 4. Le contrat

### Définition et principes
- **Contrat** : accord de volontés entre deux ou plusieurs personnes destiné à créer, modifier, transmettre ou éteindre des **obligations** (art. 1101 C. civ.).
- **Liberté contractuelle** (art. 1102) : on est libre de contracter ou non, de choisir son cocontractant et le contenu, dans les limites de l'ordre public.
- **Force obligatoire** (art. 1103) : « les contrats légalement formés tiennent lieu de loi à ceux qui les ont faits ».
- **Effet relatif** (art. 1199) : le contrat ne crée d'obligations **qu'entre les parties**, pas envers les tiers.
- **Bonne foi** (art. 1104) : obligatoire dans la négociation, la formation et l'exécution.

### Les conditions de validité (art. 1128 C. civ.)

| Condition | Détail |
|---|---|
| **Consentement** des parties | libre et éclairé, sans vice |
| **Capacité** de contracter | pas de mineur ou majeur protégé seul |
| **Contenu licite et certain** | prestation possible, déterminée ou déterminable, conforme à l'ordre public |

### Les vices du consentement

| Vice | Définition | Article |
|---|---|---|
| **Erreur** | fausse représentation de la réalité sur une **qualité essentielle** de la prestation ou du cocontractant | 1132 |
| **Dol** | **manœuvres, mensonges ou silence intentionnel** (réticence dolosive) d'une partie pour tromper l'autre | 1137 |
| **Violence** | **contrainte** (physique ou morale) qui force à contracter ; inclut l'**abus de l'état de dépendance** | 1140, 1143 |

- **Obligation précontractuelle d'information** (art. 1112-1) : la partie qui connaît une information **déterminante** pour l'autre doit la lui communiquer.

### La sanction : la nullité
- Le contrat nul est **anéanti rétroactivement** : il est censé n'avoir jamais existé, on se **restitue** ce qu'on a reçu.
- **Nullité relative** : protège un **intérêt privé** (vice du consentement, incapacité) → seule la partie protégée peut l'invoquer.
- **Nullité absolue** : protège l'**intérêt général** (contenu illicite) → toute personne intéressée peut l'invoquer.
- Délai pour agir : **5 ans** (prescription de droit commun).

### L'inexécution du contrat (art. 1217 C. civ.)
La victime d'une inexécution peut, après **mise en demeure** :

| Sanction | Principe |
|---|---|
| **Exception d'inexécution** | suspendre sa propre obligation (« je ne paie pas tant que tu ne livres pas ») |
| **Exécution forcée en nature** | obliger le débiteur à exécuter (sauf si impossible ou disproportionné) |
| **Réduction du prix** | en cas d'exécution imparfaite |
| **Résolution** | anéantir le contrat (clause résolutoire, notification ou décision du juge) |
| **Dommages et intérêts** | réparer le préjudice causé par l'inexécution |

- **Force majeure** (art. 1218) : événement **échappant au contrôle** du débiteur, **imprévisible** lors de la conclusion du contrat et **irrésistible** (on ne peut pas l'éviter) → le débiteur est **libéré**, pas de dommages et intérêts.
- **Imprévision** (art. 1195) : un changement imprévisible rend l'exécution **excessivement onéreuse** → on peut demander une **renégociation**.
- **Obligation de moyens** (faire de son mieux : la victime doit prouver une faute) / **obligation de résultat** (atteindre le résultat : la faute est présumée). Le prestataire informatique a aussi un **devoir de conseil** envers un client non professionnel de l'informatique.

### Les clauses à connaître

| Clause | Rôle | Limite |
|---|---|---|
| **Limitative de responsabilité** | plafonne les dommages et intérêts | **réputée non écrite** si elle vide de sa substance l'**obligation essentielle** (art. 1170, arrêt *Chronopost*) ou en cas de faute lourde |
| **Pénale** | montant forfaitaire dû en cas d'inexécution | le juge peut le **modérer** ou l'augmenter s'il est manifestement excessif ou dérisoire (art. 1231-5) |
| **Abusive** | crée un **déséquilibre significatif** au détriment du consommateur ou de l'adhérent | **réputée non écrite** (art. 1171 C. civ., L212-1 C. conso) |
| **Réserve de propriété** | le vendeur reste propriétaire jusqu'au paiement complet | |
| **Confidentialité** | interdit de divulguer des informations | |
| **Résolutoire** | le contrat est résolu automatiquement en cas de manquement | |
| **Attributive de compétence** | désigne le tribunal compétent | seulement entre commerçants |

### Le contrat électronique
- Formation : le client doit pouvoir **vérifier le détail de sa commande et corriger les erreurs** avant de confirmer (**double clic**, art. 1127-2 C. civ.).
- Le vendeur **accuse réception** de la commande sans délai.
- **Droit de rétractation de 14 jours** pour le **consommateur** qui achète à distance, sans motif ni pénalité (art. L221-18 C. conso). Pas pour un professionnel.
- **Signature électronique** = même valeur que la signature manuscrite si elle est fiable (art. 1367).
- Contrats informatiques fréquents : **licence** de logiciel (droit d'utiliser), **SaaS** (logiciel en ligne par abonnement), **maintenance**, **développement spécifique**, **infogérance**, **hébergement**.

## 5. La responsabilité

### Responsabilité civile : réparer un dommage

| | Contractuelle | Extracontractuelle (délictuelle) |
|---|---|---|
| **Quand** | dommage causé par l'**inexécution d'un contrat** | dommage causé **hors contrat** |
| **Texte** | art. 1231-1 C. civ. | art. 1240 et suivants C. civ. |

**Trois conditions cumulatives :**

```flux
Fait générateur -> Lien de causalité -> Dommage
```

- **Dommage** : **certain**, **direct**, **personnel** et **légitime** ; il peut être **matériel**, **corporel** ou **moral**.
- **Lien de causalité** : le dommage doit être la conséquence du fait générateur.
- **Faits générateurs** (responsabilité extracontractuelle) :
  - **faute** personnelle (art. 1240), y compris imprudence ou négligence (art. 1241) ;
  - **fait des choses** dont on a la garde (art. 1242 al. 1) ;
  - **fait d'autrui** : parents pour leurs enfants mineurs, **commettants du fait de leurs préposés** (l'employeur répond des dommages causés par son salarié dans ses fonctions, art. 1242 al. 5) ;
  - **produits défectueux** (art. 1245) : le producteur est responsable même sans faute.
- **Causes d'exonération** : **force majeure**, **fait d'un tiers**, **faute de la victime** (totale ou partielle).
- **Réparation** : **intégrale** (tout le préjudice, rien que le préjudice), en général par des **dommages et intérêts**. Délai : **5 ans**.

### Responsabilité pénale : punir une infraction
- **Infraction** : comportement interdit et puni par la loi. 3 éléments : **légal** (un texte), **matériel** (l'acte), **moral** (l'intention ou l'imprudence).
- 3 catégories : **contravention** (amende), **délit** (prison jusqu'à 10 ans, amende), **crime** (réclusion).
- **Principe de légalité** : pas de peine sans texte. Une **personne morale** peut être pénalement responsable (art. 121-2 C. pén.).
- Exemples numériques : **accès ou maintien frauduleux dans un STAD** (art. 323-1 C. pén., jusqu'à 3 ans et 100 000 €), entrave au fonctionnement, introduction ou modification de données, usurpation d'identité numérique, contrefaçon.

## 6. Choisir la structure juridique de l'entreprise

### Entreprise individuelle ou société ?
- **Entreprise individuelle (EI)** : l'entrepreneur exerce **seul, en son nom**, sans créer de personne morale. Depuis la loi du 14 février 2022 (en vigueur le 15 mai 2022), son **patrimoine professionnel est séparé** de son patrimoine personnel automatiquement : les créanciers professionnels ne peuvent saisir que les biens utiles à l'activité. La **micro-entreprise** est un régime fiscal et social simplifié de l'EI.
- **Société** : créée par un **contrat** (les **statuts**) entre un ou plusieurs **associés** qui font des **apports** (en numéraire = argent, en nature = biens, en industrie = travail) pour partager les **bénéfices** ou les **économies**. Elle a la **personnalité morale** dès l'**immatriculation au RCS**.

### Les principales sociétés

| | EURL / SARL | SASU / SAS | SA | SNC |
|---|---|---|---|---|
| **Associés** | 1 / 2 à 100 | 1 / 2 ou plus | 2 minimum (7 si cotée) | 2 minimum |
| **Capital minimum** | libre (1 €) | libre (1 €) | **37 000 €** | libre |
| **Responsabilité** | limitée aux **apports** | limitée aux **apports** | limitée aux **apports** | **indéfinie et solidaire** |
| **Dirigeant** | **gérant** | **président** (obligatoire) | conseil d'administration + DG | gérant |
| **Titres** | parts sociales | actions | actions | parts sociales |
| **Point fort** | cadre légal sécurisant | **grande liberté statutaire**, entrée d'investisseurs facile | lever beaucoup de capitaux | confiance des créanciers |

- **Critères de choix** : nombre d'associés, **responsabilité** souhaitée, capital disponible, **statut social du dirigeant** (gérant majoritaire de SARL = travailleur non salarié ; président de SAS = assimilé salarié), fiscalité (impôt sur le revenu ou **impôt sur les sociétés**), besoin de lever des fonds, image.
- Démarches : rédaction des **statuts**, dépôt du capital, annonce légale, **immatriculation** via le **guichet unique** de l'INPI.

## 7. Le droit et le numérique

### La propriété intellectuelle

| Protection | Objet | Conditions | Durée |
|---|---|---|---|
| **Droit d'auteur** | œuvre de l'esprit : texte, image, musique, **logiciel**, site web | **originalité** (empreinte de la personnalité), **mise en forme** ; **sans dépôt** | vie de l'auteur **+ 70 ans** (droits patrimoniaux) |
| **Brevet** | **invention** technique | nouvelle, inventive, application industrielle ; **dépôt à l'INPI** | **20 ans** |
| **Marque** | signe distinctif (nom, logo, son) | distinctive, disponible, licite ; **dépôt à l'INPI** | **10 ans**, renouvelable indéfiniment |
| **Droit des bases de données** | contenu d'une base | **investissement substantiel** du producteur | 15 ans |
| **Nom de domaine** | adresse d'un site | enregistrement : **premier arrivé, premier servi** | durée de l'abonnement |

- Le droit d'auteur protège la **forme**, pas les **idées** : un **algorithme**, une idée, une méthode ne sont pas protégés en eux-mêmes.
- **Droits moraux** (perpétuels, inaliénables : paternité, respect de l'œuvre…) et **droits patrimoniaux** (exploiter l'œuvre, la céder, la vendre).
- **Logiciel créé par un salarié** dans l'exercice de ses fonctions : les droits patrimoniaux appartiennent **automatiquement à l'employeur** (art. L113-9 CPI). Pour un **freelance**, il faut un **contrat de cession** écrit, sinon il reste titulaire des droits.
- Un logiciel n'est **pas brevetable « en tant que tel »** en Europe.
- **Licence libre** (GPL, MIT…) : l'auteur autorise l'utilisation, la modification et la diffusion, selon des conditions ; **licence propriétaire** : usage seul, code fermé.
- Atteinte à ces droits = **contrefaçon** (délit civil et pénal). La copie privée d'un logiciel n'est pas autorisée, seule une **copie de sauvegarde**.

### La protection des données personnelles (RGPD)
- **RGPD** : règlement européen 2016/679, applicable depuis le **25 mai 2018**, complété en France par la loi **Informatique et libertés** (1978). Autorité de contrôle : la **CNIL**.
- **Donnée personnelle** : toute information se rapportant à une personne **identifiée ou identifiable** (nom, e-mail, IP, photo…). **Traitement** : toute opération sur ces données (collecte, stockage, consultation…).
- **Bases légales** (une est obligatoire) : **consentement**, exécution d'un **contrat**, **obligation légale**, sauvegarde des intérêts vitaux, mission d'intérêt public, **intérêt légitime**.
- **Principes** : finalité déterminée, **minimisation**, exactitude, **durée de conservation limitée**, sécurité, transparence.
- **Droits** des personnes : information, **accès**, **rectification**, **effacement** (droit à l'oubli), opposition, limitation, **portabilité**.
- **Obligations** : registre des traitements, **protection des données dès la conception et par défaut**, **DPO** dans certains cas, **AIPD** si risque élevé, notification des **violations à la CNIL sous 72 h**, contrat avec les **sous-traitants**.
- **Sanctions** : jusqu'à **20 M€ ou 4 % du chiffre d'affaires mondial**.
- Autres textes européens du numérique : **DSA** (responsabilité des plateformes sur les contenus illicites), **DMA** (obligations des très grandes plateformes, les « contrôleurs d'accès »), **AI Act** (règlement sur l'IA, classement des systèmes selon leur niveau de risque).

## 8. Le droit du travail

### Le contrat de travail
- **Contrat de travail** : une personne (le salarié) s'engage à travailler pour le compte et sous la direction d'une autre (l'employeur) moyennant une rémunération.
- **3 éléments** : **prestation de travail**, **rémunération**, **lien de subordination**.
- **Lien de subordination** : l'employeur a le pouvoir de **donner des ordres**, d'en **contrôler l'exécution** et de **sanctionner** les manquements (Cass. soc., 13 nov. 1996, *Société générale*). C'est le critère décisif : le juge **requalifie** en contrat de travail un faux contrat d'indépendant si ce lien existe (ex. : livreurs *Take Eat Easy* 2018, chauffeurs *Uber* 2020).

### CDI, CDD et période d'essai
- **CDI** : la forme **normale** et générale de la relation de travail.
- **CDD** : **écrit obligatoire**, seulement pour un **motif précis** (remplacement d'un salarié absent, accroissement temporaire d'activité, emploi saisonnier…), jamais pour un emploi durable ; durée maximale en général **18 mois** renouvellements compris ; **indemnité de fin de contrat de 10 %**. Sinon : **requalification en CDI**.
- **Période d'essai** (CDI) : **2 mois** (ouvriers, employés), **3 mois** (agents de maîtrise, techniciens), **4 mois** (cadres), renouvelable une fois si un accord de branche le prévoit. Chaque partie peut rompre librement (avec un délai de prévenance).

### Les clauses du contrat de travail

| Clause | Conditions de validité |
|---|---|
| **Non-concurrence** | **5 conditions cumulatives** : protéger les **intérêts légitimes** de l'entreprise, **limitée dans le temps**, **limitée dans l'espace**, tenir compte de l'**emploi** du salarié, **contrepartie financière** (Cass. soc., 10 juill. 2002). Moyen mnémotechnique : *Intérêts, Temps, Espace, Emploi, Argent* |
| **Mobilité** | **zone géographique précisément définie**, mise en œuvre de bonne foi |
| **Confidentialité** | ne pas divulguer les informations de l'entreprise (même après le contrat) |
| **Exclusivité** | justifiée et proportionnée ; pas pour un temps partiel |
| **Dédit-formation** | rembourser une formation coûteuse en cas de départ anticipé |

- **Modification du contrat** (rémunération, qualification, durée du travail, lieu hors secteur) → **accord du salarié** obligatoire.
- **Changement des conditions de travail** (horaires, tâches de même qualification) → l'employeur peut l'imposer (**pouvoir de direction**).

### Le pouvoir de l'employeur et les libertés du salarié
- Pouvoirs de l'employeur : **direction**, **réglementaire** (règlement intérieur, charte informatique), **disciplinaire** (sanctions : avertissement, mise à pied, licenciement ; procédure à respecter).
- **Libertés** : « nul ne peut apporter aux droits des personnes et aux libertés individuelles et collectives des restrictions qui ne seraient pas **justifiées par la nature de la tâche** à accomplir ni **proportionnées au but recherché** » (art. **L1121-1** C. trav.).
- **Cybersurveillance** (contrôle des courriels, de la navigation, géolocalisation, vidéo) : licite si le salarié est **informé préalablement** (L1222-4), si le **CSE est consulté** et si le dispositif est **proportionné**.
- Les fichiers et courriels sur l'ordinateur professionnel sont **présumés professionnels** : l'employeur peut les ouvrir, **sauf** s'ils sont identifiés comme **« personnel »** (il faut alors la présence du salarié ou un motif grave).
- **Télétravail** (L1222-9) : mis en place par accord collectif, charte, ou simple accord entre employeur et salarié ; le télétravailleur a **les mêmes droits** que les autres salariés ; l'employeur doit respecter sa vie privée. **Droit à la déconnexion** : le salarié n'a pas à répondre en dehors de ses heures.

### La rupture du contrat de travail

| Mode | Initiative | Point clé |
|---|---|---|
| **Démission** | salarié | volonté **claire et non équivoque** ; préavis |
| **Licenciement pour motif personnel** | employeur | **cause réelle et sérieuse** (faute, insuffisance professionnelle) ; entretien préalable ; faute grave = pas de préavis |
| **Licenciement économique** | employeur | difficultés économiques, mutations technologiques, réorganisation, cessation d'activité |
| **Rupture conventionnelle** | commun accord | convention **homologuée** par l'administration (DREETS) ; ouvre droit au chômage |
| **Fin de CDD** | — | à l'échéance prévue |

- Litiges entre employeur et salarié : **conseil de prud'hommes**.
- **Travailleurs des plateformes** : une directive européenne de 2024 crée une **présomption de salariat** quand la plateforme contrôle le travail (à transposer d'ici fin 2026).

## 9. Le droit de la concurrence

### Les pratiques anticoncurrentielles (interdites)
- **Ententes** : accords entre entreprises pour fausser la concurrence (fixer les prix ensemble, se répartir les marchés) — art. 101 TFUE, L420-1 C. com.
- **Abus de position dominante** : une entreprise dominante en profite pour évincer ses concurrents (prix prédateurs, ventes liées, refus d'accès) — art. 102 TFUE, L420-2 C. com. **Être dominant n'est pas interdit, en abuser l'est.**
- **Contrôle des concentrations** : les fusions et rachats importants doivent être **autorisés**.
- Autorités : **Autorité de la concurrence** (France), **Commission européenne** (UE). Amendes jusqu'à **10 % du chiffre d'affaires mondial**.

### La concurrence déloyale
Fondée sur la **responsabilité civile** (art. 1240) : il faut une faute, un dommage et un lien de causalité.

| Faute | Exemple |
|---|---|
| **Dénigrement** | critiquer publiquement les produits d'un concurrent |
| **Confusion** | imiter le nom, le logo ou le site d'un concurrent |
| **Désorganisation** | débaucher massivement ses salariés, voler son fichier clients |
| **Parasitisme** | profiter sans rien payer des investissements ou de la notoriété d'un autre |

## 10. Questions d'évaluation types et réponses modèles

> 📌 Si tu ne sais pas sur quel chapitre tombe l'évaluation, entraîne-toi sur **ces questions** : elles couvrent tout le programme de droit.

### Sources et organisation
- **Qu'est-ce qu'une règle de droit ?** Une règle **générale, abstraite, obligatoire et sanctionnée** par l'État.
- **Quelle différence entre un règlement européen et une directive ?** Le règlement s'applique **directement** dans tous les États ; la directive doit être **transposée** dans la loi nationale.
- **Quel est le rôle de la Cour de cassation ?** Elle ne rejuge pas les faits : elle vérifie la **bonne application du droit** par les juges du fond ; elle **casse** ou **rejette** le pourvoi.
- **Quel tribunal pour un litige entre un salarié et son employeur ?** Le **conseil de prud'hommes**. Entre deux sociétés ? Le **tribunal de commerce**. Avec l'administration ? Le **tribunal administratif**.
- **Comment prouver un contrat de 3 000 € ?** Par un **écrit** (papier ou électronique), obligatoire pour un acte juridique de plus de 1 500 €.

### Contrat
- **Quelles sont les conditions de validité d'un contrat ?** Consentement libre et éclairé, capacité, contenu licite et certain (art. 1128).
- **Un vendeur a caché un défaut connu du logiciel vendu. Recours ?** **Dol par réticence** (art. 1137) → **nullité relative** du contrat et éventuellement dommages et intérêts.
- **Le prestataire ne livre pas l'application. Que faire ?** Mettre en **demeure**, puis choisir parmi les sanctions de l'art. 1217 : exception d'inexécution, exécution forcée, réduction du prix, **résolution**, dommages et intérêts.
- **Le prestataire invoque une cyberattaque pour ne pas livrer. Est-ce une force majeure ?** Seulement si l'événement était **imprévisible**, **irrésistible** et **échappait à son contrôle** (art. 1218). Une attaque contre un système mal protégé n'est en général **pas** irrésistible.
- **Une clause limite la responsabilité du prestataire à 100 €. Valable ?** Non si elle **vide de sa substance l'obligation essentielle** du contrat (art. 1170) : elle est réputée non écrite.
- **Un client particulier veut annuler une commande passée en ligne il y a 8 jours. Peut-il ?** Oui : **droit de rétractation de 14 jours** pour le consommateur (L221-18 C. conso).

### Responsabilité
- **Quelles sont les conditions de la responsabilité civile ?** Un **fait générateur**, un **dommage** et un **lien de causalité**.
- **Un salarié cause un dommage à un client pendant sa mission. Qui est responsable ?** L'**employeur**, en tant que **commettant** du fait de son **préposé** (art. 1242 al. 5).
- **Quelle différence entre responsabilité civile et pénale ?** La civile **répare** un dommage (dommages et intérêts) ; la pénale **punit** une infraction (amende, prison).
- **Un étudiant s'introduit dans le serveur de son lycée. Que risque-t-il ?** Le délit d'**accès frauduleux à un STAD** (art. 323-1 C. pén.).

### Structures
- **Pourquoi choisir une SAS plutôt qu'une SARL ?** Pour la **liberté de rédaction des statuts**, la facilité d'entrée de nouveaux investisseurs et le statut **assimilé salarié** du président.
- **Quelle est la responsabilité des associés d'une SARL ?** **Limitée au montant de leurs apports**.
- **Un entrepreneur individuel risque-t-il sa maison ?** En principe **non** depuis 2022 : son patrimoine personnel est **séparé** de son patrimoine professionnel.

### Numérique
- **Qui est propriétaire du logiciel développé par un salarié ?** L'**employeur** (droits patrimoniaux, art. L113-9 CPI). Par un **freelance** ? Le freelance, **sauf contrat de cession**.
- **Faut-il déposer un logiciel pour qu'il soit protégé ?** **Non** : le droit d'auteur naît de la **création**, s'il est original. Le dépôt (APP, huissier, enveloppe Soleau) sert seulement de **preuve de date**.
- **Comment protéger le nom de son application ?** En déposant une **marque** à l'**INPI** (10 ans renouvelables).
- **Une entreprise peut-elle collecter des données personnelles sans consentement ?** Oui si elle a **une autre base légale** (contrat, obligation légale, intérêt légitime…), mais elle doit respecter les principes du RGPD et informer les personnes.
- **Que faire en cas de fuite de données ?** **Notifier la CNIL sous 72 h**, informer les personnes si le risque est élevé, documenter la violation.

### Travail
- **Quels sont les éléments du contrat de travail ?** Prestation de travail, rémunération, **lien de subordination**.
- **Une clause de non-concurrence sans contrepartie financière est-elle valable ?** **Non** : les 5 conditions sont cumulatives.
- **L'employeur peut-il lire les courriels d'un salarié ?** Oui pour les courriels **professionnels** (présumés tels), **pas** ceux identifiés « **personnel** », et seulement avec un dispositif **déclaré, proportionné**, après information des salariés et du CSE.
- **L'employeur peut-il imposer un nouveau lieu de travail ?** Oui s'il s'agit du **même secteur géographique** ou d'une **clause de mobilité** valable ; sinon c'est une **modification du contrat** qui exige l'accord du salarié.
- **Un CDD a été conclu sans écrit. Conséquence ?** Il est **requalifié en CDI**.

### Concurrence
- **Deux entreprises s'entendent sur leurs prix. Est-ce légal ?** Non, c'est une **entente** illicite (L420-1 C. com., art. 101 TFUE).
- **Un concurrent copie le logo et le site de l'entreprise. Action ?** Action en **concurrence déloyale** (confusion) fondée sur l'art. 1240, et en **contrefaçon** si la marque est déposée.
"""

F = []
def card(front, back):
    F.append({"front": front, "back": back.strip()})

card("Comment répondre à une question juridique ?", r"""
```flux
Faits qualifiés -> Problème juridique -> Règles de droit -> Application + conclusion
```

| Étape | Astuce |
|---|---|
| **Faits** | traduis-les en mots juridiques |
| **Problème** | une ==question générale==, sans les noms |
| **Règles** | article + principe du cours |
| **Application** | « ==En l'espèce==… donc… » |

> ⚠️ Toujours **conclure** : oui / non / à quelles conditions.
""")

card("Règle de droit et hiérarchie des normes", r"""
**Règle de droit** = ==générale, abstraite, obligatoire, sanctionnée==.

```arbre
Constitution (bloc de constitutionnalité)
  Traités et droit de l'UE
    Lois et ordonnances
      Règlements (décrets, arrêtés)
        Contrats, conventions collectives
```

| Règlement UE | Directive UE |
|---|---|
| s'applique **directement** | doit être **transposée** |
""")

card("Quel tribunal pour quel litige ?", r"""
| Litige | Juridiction |
|---|---|
| civil (particuliers) | **tribunal judiciaire** |
| entre sociétés, commerçants | **tribunal de commerce** |
| salarié / employeur | **conseil de prud'hommes** |
| avec l'administration | **tribunal administratif** |
| délit | **tribunal correctionnel** |

```flux
1re instance -> Cour d'appel -> Cour de cassation
```

> ⚠️ La Cour de cassation ==ne rejuge pas les faits==, seulement le droit.
""")

card("Comment prouver en justice ?", r"""
| | Preuve |
|---|---|
| **Fait juridique** (accident) | ==libre== |
| **Acte juridique** (contrat) > 1 500 € | ==écrit obligatoire== |

- **Charge** : celui qui réclame doit prouver (art. 1353)
- **Écrit électronique** = écrit papier (art. 1366)
- **Signature électronique** = manuscrite (art. 1367)
""")

card("Personne physique, personne morale, patrimoine", r"""
| | Existe… |
|---|---|
| **Personne physique** | de la naissance au décès |
| **Personne morale** | de l'==immatriculation au RCS== à la dissolution |

- **Personnalité juridique** : être titulaire de droits et d'obligations
- **Patrimoine** : biens + dettes, ==gage des créanciers==
- **Incapables** : mineurs, majeurs sous tutelle / curatelle
""")

card("Quelles conditions pour qu'un contrat soit valable ?", r"""
==Art. 1128 C. civ.==

| Condition | Sinon |
|---|---|
| **Consentement** libre et éclairé | vice → nullité relative |
| **Capacité** | nullité relative |
| **Contenu licite et certain** | nullité absolue |

**Principes :** liberté contractuelle (1102), **force obligatoire** (1103), effet relatif (1199), bonne foi (1104).
""")

card("Erreur, dol, violence : comment les distinguer ?", r"""
| Vice | Idée | Art. |
|---|---|---|
| **Erreur** | je me suis ==trompé tout seul== sur une qualité essentielle | 1132 |
| **Dol** | on m'a ==trompé exprès== (mensonge, silence) | 1137 |
| **Violence** | on m'a ==forcé== (y compris abus de dépendance) | 1140 |

**Sanction :** ==nullité relative== (5 ans), restitutions + dommages et intérêts.
""")

card("Que faire si un contrat n'est pas exécuté ?", r"""
==Mise en demeure==, puis (art. 1217) :

| Sanction | |
|---|---|
| **Exception d'inexécution** | je suspends mon obligation |
| **Exécution forcée** | j'oblige à exécuter |
| **Réduction du prix** | exécution imparfaite |
| **Résolution** | j'anéantis le contrat |
| **Dommages et intérêts** | je répare mon préjudice |

> ⚠️ **Force majeure** (1218) = ==imprévisible + irrésistible + extérieure== → débiteur libéré.
""")

card("Quelles clauses du contrat connaître ?", r"""
| Clause | Limite |
|---|---|
| **Limitative de responsabilité** | nulle si elle vide l'==obligation essentielle== (1170, *Chronopost*) |
| **Pénale** | le juge peut la ==modérer== (1231-5) |
| **Abusive** | ==déséquilibre significatif== → réputée non écrite |
| **Réserve de propriété** | propriétaire jusqu'au paiement |
| **Confidentialité** | ne rien divulguer |
""")

card("Contrat électronique : quelles règles ?", r"""
```flux
Panier -> Récapitulatif + correction -> Confirmation (double clic) -> Accusé de réception
```

| Règle | Texte |
|---|---|
| **Double clic** | art. 1127-2 C. civ. |
| **Rétractation 14 jours** (==consommateur== seulement) | L221-18 C. conso |
| **Signature électronique** = manuscrite | art. 1367 C. civ. |

> 💡 Contrats informatiques : licence, SaaS, maintenance, hébergement, infogérance.
""")

card("Quand engage-t-on sa responsabilité civile ?", r"""
```flux
Fait générateur -> Lien de causalité -> Dommage
```

| Fait générateur | Art. |
|---|---|
| faute, négligence | 1240, 1241 |
| fait des choses | 1242 al. 1 |
| ==employeur du fait du salarié== | 1242 al. 5 |
| produit défectueux | 1245 |

**Exonération :** force majeure, fait d'un tiers, faute de la victime.
""")

card("Responsabilité civile ou pénale ?", r"""
| | Civile | Pénale |
|---|---|---|
| **But** | ==réparer== un dommage | ==punir== une infraction |
| **Sanction** | dommages et intérêts | amende, prison |
| **Juge** | civil | pénal |

**Infraction** : élément légal + matériel + moral.

> 💡 Piratage d'un serveur = **accès frauduleux à un STAD** (art. 323-1 C. pén.).
""")

card("Quelle structure juridique choisir ?", r"""
| Forme | Responsabilité |
|---|---|
| **EI** (1 pers.) | patrimoine pro ==séparé== |
| **EURL / SARL** | limitée aux apports |
| **SASU / SAS** | limitée aux apports |
| **SA** | limitée aux apports |
| **SNC** | ==indéfinie et solidaire== |

- **Capital min.** : 1 €, sauf ==SA : 37 000 €==
- **SARL** : 2 à 100 associés ; **SA** : 2 minimum

> 💡 **SAS** = liberté statutaire, président ==assimilé salarié==.
""")

card("Comment protéger une création ?", r"""
| | Dépôt | Durée |
|---|---|---|
| **Droit d'auteur** (logiciel, site) | ==non== | vie + 70 ans |
| **Brevet** (invention) | INPI | 20 ans |
| **Marque** (nom, logo) | INPI | ==10 ans renouvelables== |
| **Base de données** | non | 15 ans |

> ⚠️ Une ==idée, un algorithme== ne sont pas protégés.
""")

card("Logiciel : qui en est propriétaire ?", r"""
| Développé par | Droits patrimoniaux |
|---|---|
| **Salarié** dans ses fonctions | ==employeur== (art. L113-9 CPI) |
| **Freelance** | le freelance, sauf ==contrat de cession== écrit |

- Droits **moraux** : perpétuels, restent à l'auteur
- Copie non autorisée = **contrefaçon**
- Licence **libre** (GPL, MIT) ≠ **propriétaire**
""")

card("RGPD : l'essentiel pour le droit", r"""
| | |
|---|---|
| **Bases légales** | consentement, contrat, obligation légale, ==intérêt légitime==… |
| **Principes** | finalité, minimisation, durée limitée, sécurité |
| **Droits** | accès, rectification, effacement, portabilité |
| **Fuite** | ==CNIL sous 72 h== |
| **Sanction** | 20 M€ ou 4 % du CA mondial |

> 💡 Autres textes : **DSA**, **DMA**, **AI Act**.
""")

card("Contrat de travail : éléments et types", r"""
**3 éléments :** prestation + rémunération + ==lien de subordination== (ordres, contrôle, sanction).

| | CDI | CDD |
|---|---|---|
| Forme | normale | ==écrit== |
| Motif | libre | limité |
| Durée | illimitée | 18 mois max |

> ⚠️ CDD irrégulier → ==requalification en CDI==. Faux indépendant → requalification (*Uber*).
""")

card("Quelles clauses dans un contrat de travail ?", r"""
**Non-concurrence : 5 conditions cumulatives**

==Intérêts, Temps, Espace, Emploi, Argent==

| Autres clauses | Condition |
|---|---|
| **Mobilité** | zone géographique ==définie== |
| **Confidentialité** | |
| **Exclusivité** | justifiée, proportionnée |
""")

card("Pouvoir de l'employeur et cybersurveillance", r"""
==Art. L1121-1== : restrictions aux libertés **justifiées** par la tâche et **proportionnées**.

| Dispositif licite si… |
|---|
| salariés ==informés avant== (L1222-4) |
| ==CSE consulté== |
| proportionné au but |

> ⚠️ Fichiers et mails pro = présumés professionnels, **sauf** marqués ==« personnel »==.

**Télétravail** : mêmes droits ; **droit à la déconnexion**.
""")

card("Comment rompre un contrat de travail ?", r"""
| Mode | Point clé |
|---|---|
| **Démission** | volonté claire et non équivoque |
| **Licenciement personnel** | ==cause réelle et sérieuse== + entretien préalable |
| **Licenciement économique** | difficultés, mutations, réorganisation |
| **Rupture conventionnelle** | commun accord ==homologué== |

**Litige :** conseil de prud'hommes.
""")

card("Concurrence : qu'est-ce qui est interdit ?", r"""
| Pratique | Exemple |
|---|---|
| **Entente** | fixer les prix ensemble |
| **Abus de position dominante** | évincer les concurrents |
| **Concurrence déloyale** (art. 1240) | dénigrement, ==confusion==, désorganisation, parasitisme |

> ⚠️ Être dominant n'est pas interdit : ==en abuser== l'est.

**Autorités :** Autorité de la concurrence, Commission européenne.
""")

Q = []
def add(**q):
    q.setdefault("context", "")
    Q.append(q)

# --- Sources, organisation, preuve ---
add(type="multi", q="Quels sont les caractères de la règle de droit ?", choices=["Générale", "Obligatoire", "Personnelle", "Sanctionnée par l'État", "Facultative"], answers=[0, 1, 3],
    explain="La règle de droit est générale, abstraite, obligatoire et sanctionnée par l'autorité publique. C'est la sanction qui la distingue de la morale.")
add(type="ordre", q="Remets les normes dans l'ordre, de la plus haute à la plus basse.", items=["Constitution", "Traités et droit de l'Union européenne", "Lois", "Décrets et arrêtés", "Contrats"],
    explain="Chaque norme doit respecter celles qui sont au-dessus d'elle (hiérarchie des normes).")
add(type="qcm", q="Le RGPD est un règlement européen. Cela signifie qu'il…", choices=["doit être transposé par une loi française", "s'applique directement dans tous les États membres", "n'est qu'une recommandation", "ne concerne que les administrations"], answer=1,
    explain="Un règlement s'applique directement ; une directive fixe un objectif et doit être transposée.")
add(type="assoc", q="Associe chaque litige à la juridiction compétente.", pairs=[
    {"left": "Salarié contre son employeur", "right": "Conseil de prud'hommes"},
    {"left": "Litige entre deux sociétés", "right": "Tribunal de commerce"},
    {"left": "Contestation d'une décision de la mairie", "right": "Tribunal administratif"},
    {"left": "Litige civil entre particuliers", "right": "Tribunal judiciaire"}],
    explain="Choisir la bonne juridiction fait souvent partie de la réponse attendue.")
add(type="vf", q="La Cour de cassation rejuge entièrement l'affaire, les faits comme le droit.", answer=False,
   explain="Faux : elle juge seulement le droit (bonne application de la loi). Ce sont les juges du fond (1re instance, appel) qui apprécient les faits.")
add(type="qcm", context="Une entreprise a conclu oralement un contrat de développement à 8 000 € et le client conteste.", q="Comment prouver ce contrat ?",
    choices=["Par tout moyen, la preuve est libre", "Par un écrit, obligatoire au-delà de 1 500 €", "Par témoins uniquement", "Aucune preuve n'est possible"], answer=1,
    explain="Un contrat est un acte juridique : au-delà de 1 500 €, la preuve doit être écrite (art. 1359). L'écrit électronique est accepté (art. 1366).")
add(type="trou", q="Une société acquiert la personnalité morale à son immatriculation au ___ (registre).", answers=["RCS", "registre du commerce et des sociétés", "registre du commerce"],
    explain="Immatriculation au registre du commerce et des sociétés (RCS) : la société devient une personne morale.")

# --- Contrat ---
add(type="multi", q="Quelles sont les conditions de validité d'un contrat (art. 1128 C. civ.) ?", choices=["Le consentement des parties", "La capacité de contracter", "Un contenu licite et certain", "Un écrit signé", "Un prix supérieur à 1 500 €"], answers=[0, 1, 2],
    explain="Consentement, capacité, contenu licite et certain. L'écrit sert de preuve, il n'est pas une condition de validité en général.")
add(type="qcm", context="Le vendeur d'un logiciel savait qu'il ne fonctionnait pas sous Windows 11 et ne l'a pas dit à l'acheteur, alors que c'était déterminant pour lui.",
    q="Quel vice du consentement ?", choices=["Erreur", "Dol (réticence dolosive)", "Violence", "Aucun vice"], answer=1,
    explain="Le silence intentionnel sur une information déterminante est un dol par réticence (art. 1137). Sanction : nullité relative et dommages et intérêts.")
add(type="qcm", context="Une PME achète un serveur en pensant qu'il gère 500 utilisateurs ; il n'en gère que 50. Le vendeur n'a rien affirmé de faux.",
    q="Quel vice du consentement peut-elle invoquer ?", choices=["Erreur sur une qualité essentielle", "Dol", "Violence", "Abus de dépendance"], answer=0,
    explain="La PME s'est trompée seule sur une qualité essentielle : c'est une erreur (art. 1132). Il n'y a pas de manœuvre du vendeur, donc pas de dol.")
add(type="qcm", q="Quelle est la conséquence de la nullité d'un contrat ?", choices=["Le contrat est suspendu", "Le contrat est anéanti rétroactivement, on se restitue ce qu'on a reçu", "Le contrat est modifié par le juge", "Seule une amende est due"], answer=1,
    explain="La nullité efface le contrat depuis l'origine : il est censé n'avoir jamais existé.")
add(type="ordre", q="Remets dans l'ordre la démarche face à un prestataire qui ne livre pas.", items=["Constater l'inexécution", "Envoyer une mise en demeure", "Choisir une sanction de l'art. 1217", "Saisir le juge si nécessaire"],
    explain="La mise en demeure est en principe préalable aux sanctions de l'inexécution.")
add(type="multi", q="Quels sont les caractères de la force majeure (art. 1218) ?", choices=["Imprévisible lors de la conclusion du contrat", "Irrésistible", "Échappant au contrôle du débiteur", "Coûteux pour le débiteur", "Prévu au contrat"], answers=[0, 1, 2],
    explain="Les 3 caractères sont cumulatifs. Un événement simplement coûteux relève au mieux de l'imprévision (art. 1195).")
add(type="qcm", context="Le contrat de maintenance limite la responsabilité du prestataire à 50 €, alors que sa mission essentielle est de garantir la disponibilité du serveur.",
    q="Cette clause est-elle valable ?", choices=["Oui, c'est la liberté contractuelle", "Non, elle vide de sa substance l'obligation essentielle : elle est réputée non écrite", "Oui, si le client a signé", "Non, toute clause limitative est interdite"], answer=1,
    explain="Art. 1170 C. civ. (jurisprudence Chronopost) : une clause qui prive de sa substance l'obligation essentielle est réputée non écrite.")
add(type="qcm", q="Le juge peut-il modifier le montant d'une clause pénale ?", choices=["Jamais", "Oui, s'il est manifestement excessif ou dérisoire", "Seulement à la hausse", "Seulement entre consommateurs"], answer=1,
    explain="Art. 1231-5 C. civ. : le juge peut modérer ou augmenter la pénalité convenue si elle est manifestement excessive ou dérisoire.")
add(type="vf", q="Une entreprise qui achète du matériel en ligne pour son activité bénéficie du droit de rétractation de 14 jours.", answer=False,
   explain="Faux : le droit de rétractation protège le consommateur, pas le professionnel qui achète pour son activité.")
add(type="trou", q="Avant de valider une commande en ligne, le client doit pouvoir vérifier et corriger : c'est la règle du double ___.", answers=["clic", "click"],
    explain="Art. 1127-2 C. civ. : récapitulatif, correction, puis confirmation.")

# --- Responsabilité ---
add(type="multi", q="Quelles sont les conditions de la responsabilité civile ?", choices=["Un fait générateur", "Un dommage", "Un lien de causalité", "Un contrat écrit", "Une condamnation pénale"], answers=[0, 1, 2],
    explain="Les trois conditions sont cumulatives. Un contrat n'est nécessaire que pour la responsabilité contractuelle.")
add(type="qcm", context="Un technicien salarié d'une ESN efface par erreur la base de données d'un client lors d'une intervention.",
    q="Contre qui le client agit-il en priorité ?", choices=["Le technicien seul", "L'ESN, employeur responsable du fait de son préposé", "Personne, c'est un accident", "L'éditeur de la base de données"], answer=1,
    explain="Art. 1242 al. 5 C. civ. : le commettant (employeur) répond des dommages causés par son préposé dans ses fonctions. Ici, il y a aussi un contrat entre l'ESN et le client.")
add(type="assoc", q="Associe chaque situation au type de responsabilité.", pairs=[
    {"left": "Prestataire qui ne livre pas le site commandé", "right": "Civile contractuelle"},
    {"left": "Piéton blessé par un livreur", "right": "Civile extracontractuelle"},
    {"left": "Piratage du serveur d'un concurrent", "right": "Pénale"},
    {"left": "Batterie défectueuse qui prend feu", "right": "Produits défectueux"}],
    explain="Contrat → contractuelle ; hors contrat → extracontractuelle ; infraction → pénale.")
add(type="qcm", q="Quel est le but de la responsabilité pénale ?", choices=["Réparer le dommage de la victime", "Punir l'auteur d'une infraction", "Annuler un contrat", "Indemniser l'État"], answer=1,
    explain="Le pénal punit (amende, prison) ; le civil répare (dommages et intérêts). Les deux peuvent se cumuler.")
add(type="trou", q="L'accès frauduleux à un système de traitement automatisé de données est puni par l'article ___ du Code pénal.", answers=["323-1", "323 1"],
    explain="Art. 323-1 C. pén. : jusqu'à 3 ans d'emprisonnement et 100 000 € d'amende.")

# --- Structures ---
add(type="qcm", q="Quelle société impose un capital minimum de 37 000 € ?", choices=["SARL", "SAS", "SA", "EURL"], answer=2,
    explain="La SA exige 37 000 € ; SARL, EURL, SAS et SASU n'ont pas de minimum légal (1 € suffit).")
add(type="qcm", q="Dans quelle société les associés sont-ils responsables de façon indéfinie et solidaire ?", choices=["SAS", "SARL", "SNC", "SA"], answer=2,
    explain="Dans la SNC, chaque associé peut être poursuivi sur ses biens personnels pour toutes les dettes de la société.")
add(type="qcm", context="Deux amis développeurs veulent créer leur start-up, accueillir plus tard des investisseurs et rédiger librement leurs règles de fonctionnement.",
    q="Quelle forme leur conseiller ?", choices=["SNC", "SAS", "Entreprise individuelle", "SA"], answer=1,
    explain="La SAS offre une grande liberté statutaire, facilite l'entrée d'investisseurs et n'impose pas de capital minimum.")
add(type="vf", q="Depuis 2022, l'entrepreneur individuel a automatiquement un patrimoine professionnel séparé de son patrimoine personnel.", answer=True,
   explain="Vrai : loi du 14 février 2022, en vigueur le 15 mai 2022. Les créanciers professionnels ne peuvent saisir que le patrimoine professionnel (sauf exceptions).")

# --- Numérique ---
add(type="qcm", context="Léa, développeuse salariée, a créé une application pendant son temps de travail pour son employeur.",
    q="À qui appartiennent les droits patrimoniaux sur ce logiciel ?", choices=["À Léa, car elle est l'auteur", "À l'employeur, automatiquement", "À Léa et l'employeur pour moitié", "À personne, sans dépôt"], answer=1,
    explain="Art. L113-9 CPI : les droits patrimoniaux sur un logiciel créé par un salarié dans l'exercice de ses fonctions sont dévolus à l'employeur.")
add(type="qcm", context="Une entreprise fait développer son site par un freelance, sans contrat écrit de cession de droits.",
    q="Qui détient les droits d'auteur sur le code ?", choices=["L'entreprise, car elle a payé", "Le freelance", "L'INPI", "Personne"], answer=1,
    explain="Sans contrat de cession écrit, le freelance reste titulaire des droits patrimoniaux. Payer la prestation ne suffit pas.")
add(type="vf", q="Pour être protégé par le droit d'auteur, un logiciel doit être déposé à l'INPI.", answer=False,
   explain="Faux : le droit d'auteur naît de la création, sans formalité, si l'œuvre est originale. Un dépôt peut seulement servir de preuve de date.")
add(type="assoc", q="Associe chaque création à sa protection.", pairs=[
    {"left": "Le code source d'une application", "right": "Droit d'auteur"},
    {"left": "Le nom et le logo de l'application", "right": "Marque"},
    {"left": "Une invention technique nouvelle", "right": "Brevet"},
    {"left": "L'adresse du site web", "right": "Nom de domaine"}],
    explain="Code = droit d'auteur ; signe distinctif = marque (INPI, 10 ans) ; invention = brevet (20 ans) ; adresse = nom de domaine.")
add(type="qcm", q="Combien de temps dure la protection d'une marque déposée ?", choices=["5 ans", "10 ans, renouvelable indéfiniment", "20 ans, non renouvelable", "70 ans après la mort du créateur"], answer=1,
    explain="Une marque est protégée 10 ans et peut être renouvelée indéfiniment. Le brevet dure 20 ans ; le droit d'auteur, la vie + 70 ans.")
add(type="qcm", q="Un site de vente en ligne peut-il traiter l'adresse de livraison du client sans lui demander son consentement ?", choices=["Non, le consentement est toujours obligatoire", "Oui, la base légale est l'exécution du contrat", "Oui, aucune règle ne s'applique", "Seulement avec l'accord de la CNIL"], answer=1,
    explain="Le consentement n'est qu'une des bases légales : l'adresse est nécessaire à l'exécution du contrat de vente.")

# --- Travail ---
add(type="qcm", q="Quel élément distingue le contrat de travail d'un contrat de prestation de service ?", choices=["La rémunération", "Le lien de subordination", "La durée", "Le lieu de travail"], answer=1,
    explain="Le lien de subordination (ordres, contrôle, sanction) est le critère décisif ; c'est lui qui permet de requalifier un faux indépendant en salarié.")
add(type="qcm", context="Un développeur est embauché en CDD pendant 3 ans pour assurer la maintenance permanente du logiciel de gestion de l'entreprise.",
    q="Que risque l'employeur ?", choices=["Rien", "La requalification du CDD en CDI", "Une simple amende", "La nullité du contrat sans conséquence"], answer=1,
    explain="Un CDD ne peut pas pourvoir durablement un emploi lié à l'activité normale de l'entreprise : il est requalifié en CDI.")
add(type="multi", q="Quelles conditions doit remplir une clause de non-concurrence ?", choices=["Protéger les intérêts légitimes de l'entreprise", "Être limitée dans le temps et l'espace", "Prévoir une contrepartie financière", "Être signée devant notaire", "Tenir compte de l'emploi du salarié"], answers=[0, 1, 2, 4],
    explain="5 conditions cumulatives (Cass. soc., 10 juillet 2002) : Intérêts, Temps, Espace, Emploi, Argent. Il n'y a aucune exigence de notaire.")
add(type="qcm", context="L'employeur installe un logiciel qui enregistre la navigation web de tous les salariés, sans les en informer.",
    q="Ce dispositif est-il licite ?", choices=["Oui, l'ordinateur appartient à l'employeur", "Non : information préalable des salariés, consultation du CSE et proportionnalité sont obligatoires", "Oui, si le salarié a fait une faute", "Oui, sur les heures de travail"], answer=1,
    explain="Art. L1222-4 (information préalable), consultation du CSE et art. L1121-1 (proportionnalité). Un dispositif caché rend en principe la preuve contestable.")
add(type="vf", q="L'employeur peut librement ouvrir un fichier nommé « Personnel » sur l'ordinateur professionnel du salarié.", answer=False,
   explain="Faux : les fichiers identifiés comme personnels ne peuvent être ouverts qu'en présence du salarié (ou après l'avoir appelé), sauf risque ou événement particulier.")
add(type="qcm", q="Quelle rupture du contrat de travail repose sur un accord commun homologué par l'administration ?", choices=["La démission", "Le licenciement économique", "La rupture conventionnelle", "La fin de période d'essai"], answer=2,
    explain="La rupture conventionnelle est signée par les deux parties puis homologuée par la DREETS.")
add(type="trou", q="Pour être valable, un licenciement pour motif personnel doit reposer sur une cause réelle et ___.", answers=["sérieuse", "serieuse"],
    explain="Cause réelle (qui existe) et sérieuse (suffisamment grave pour justifier la rupture).")

# --- Concurrence ---
add(type="qcm", context="Trois opérateurs se mettent d'accord pour augmenter tous leurs prix de 10 % au même moment.",
    q="De quelle pratique s'agit-il ?", choices=["Concurrence déloyale", "Entente illicite", "Abus de position dominante", "Parasitisme"], answer=1,
    explain="Une entente entre concurrents pour fixer les prix est interdite (L420-1 C. com., art. 101 TFUE).")
add(type="assoc", q="Associe chaque comportement à la faute de concurrence déloyale.", pairs=[
    {"left": "Publier de fausses critiques sur un concurrent", "right": "Dénigrement"},
    {"left": "Imiter le logo d'un concurrent", "right": "Confusion"},
    {"left": "Débaucher toute l'équipe d'un concurrent", "right": "Désorganisation"},
    {"left": "Profiter de la notoriété d'une marque connue", "right": "Parasitisme"}],
    explain="La concurrence déloyale est sanctionnée sur le fondement de la responsabilité civile (art. 1240).")

data = {"title": TITLE, "subject": SUBJECT, "course": COURSE.strip(), "flashcards": F, "quiz": Q}
out = os.path.join(os.path.dirname(__file__), "..", "..", "data", "cejm-droit.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
types = {}
for q in Q:
    types[q["type"]] = types.get(q["type"], 0) + 1
print(f"{len(F)} flashcards, {len(Q)} questions {types}")
