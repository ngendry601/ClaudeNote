// Cours prêts à l'emploi : cours complet + flashcards + quiz, rédigés à la main (data/*.json)
import { state, save, createCourse, setCourseStudy, getFolder } from './store.js';
import { normalizeStudy } from './ai.js';

export const PACKS = [
  { id: 'cejm-eval-droit', version: 1, url: 'data/cejm-eval-droit.json', title: 'CEJM — Éval de droit', desc: 'Contrat de travail, clause de non-concurrence, démission, logiciel du salarié' },
  { id: 'cejm-droit', version: 2, url: 'data/cejm-droit.json', title: 'CEJM — Droit', desc: 'Tout le programme de droit + questions types et réponses modèles' },
  { id: 'cejm-eco', version: 1, url: 'data/cejm-eco.json', title: 'CEJM — Économie', desc: 'Agents, marché, État, croissance, numérique, travail, mondialisation' },
  { id: 'cejm-management', version: 1, url: 'data/cejm-management.json', title: 'CEJM — Management', desc: 'Organisations, décision, diagnostic, stratégies, structures, GRH' },
  { id: 'cejm', version: 5, url: 'data/cejm.json', title: 'CEJM — Méthode et révision express', desc: "Méthode de l'épreuve, mots clés et auteurs" },
  { id: 'cyber-slam', version: 2, url: 'data/cyber-slam.json', title: 'Cybersécurité — BTS SIO SLAM', desc: 'OWASP, failles dans le code, authentification, SSO, crypto, RGPD' },
  { id: 'anglais-sio', version: 2, url: 'data/anglais-sio.json', title: 'Anglais — BTS SIO', desc: 'Connecteurs logiques et vocabulaire informatique (cyber, IA, dev, réseaux)' },
  { id: 'cge-vrai-faux', version: 1, url: 'data/cge-vrai-faux.json', title: 'CGE — Le vrai du faux', desc: '20 références (films, jeux vidéo, livres) pour l\'essai' },
];

/** Cours prêts jamais installés sur cet appareil (un cours supprimé par l'utilisateur ne revient pas) */
export const newPacks = () => PACKS.filter((p) => !packCourse(p.id) && state.packVersions[p.id] === undefined);

export const packCourse = (id) => state.courses.find((c) => c.packId === id);
export const outdatedPacks = () => PACKS.filter((p) => !packCourse(p.id) ? false : (state.packVersions[p.id] || 0) < p.version);

export async function importPack(id) {
  const p = PACKS.find((x) => x.id === id);
  const data = normalizeStudy(await (await fetch(p.url, { cache: 'no-cache' })).json());
  let course = packCourse(id);
  if (course) Object.assign(course, { title: data.title, subject: data.subject, content: data.course, updatedAt: Date.now() });
  else {
    // si tous les cours prêts déjà installés sont dans le même dossier, le nouveau y va aussi
    const homes = new Set(state.courses.filter((c) => c.packId).map((c) => getFolder(c.folderId)?.id || ''));
    course = createCourse({ title: data.title, subject: data.subject, content: data.course, packId: id });
    if (homes.size === 1 && [...homes][0]) course.folderId = [...homes][0];
  }
  // on garde la progression des cartes qui existaient déjà (même question)
  const before = new Map(state.cards.filter((c) => c.courseId === course.id).map((c) => [c.front, c]));
  setCourseStudy(course.id, data);
  for (const c of state.cards.filter((x) => x.courseId === course.id)) {
    const old = before.get(c.front);
    if (old) Object.assign(c, { ease: old.ease, interval: old.interval, reps: old.reps, lapses: old.lapses, due: old.due, lastReview: old.lastReview });
  }
  state.packVersions[id] = p.version;
  save();
  return course;
}
