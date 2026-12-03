#!/usr/bin/env python3
"""
Akuiti.ca site generator — bilingual (EN/FR) static consulting site.

Run:  python3 build.py
Out:  HTML pages, sitemap.xml, robots.txt, llms.txt, llms-full.txt in ./ (site root = this directory)

Edit content in the PAGES/SERVICES/FAQ data structures below, then re-run.
"""
import html as html_mod
import json
import os

DOMAIN = "https://akuiti.ca"
EMAIL_GENERAL = "info@akuiti.ca"
EMAIL_JOBS = "jobs@akuiti.ca"

import hashlib

def _asset_version():
    """Fingerprint of local CSS/JS — changes whenever the assets change,
    so browsers always fetch a fresh copy after a rebuild."""
    h = hashlib.sha1()
    for p in ("assets/css/base.css", "assets/css/style.css", "assets/js/main.js"):
        h.update(open(p, "rb").read())
    return h.hexdigest()[:8]

ASSET_V = _asset_version()

# ---------------------------------------------------------------- icons ----
ICON_PATHS = {
    "shield": '<path d="M12 3 5 6v5c0 4.4 3 8.5 7 10 4-1.5 7-5.6 7-10V6l-7-3z"/><path d="m9 12 2 2 4-4.5"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.8-3.8"/>',
    "book": '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2V5z"/><path d="M4 19a2 2 0 0 1 2-2h13"/><path d="M9 7h6"/>',
    "cycle": '<path d="M3 12a9 9 0 0 1 15.5-6.2L21 8"/><path d="M21 3v5h-5"/><path d="M21 12a9 9 0 0 1-15.5 6.2L3 16"/><path d="M3 21v-5h5"/>',
    "cup": '<path d="M4 8h12v6a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5V8z"/><path d="M16 9h2a2.5 2.5 0 0 1 0 5h-2"/><path d="M7 4c0 1-.8 1-.8 2M11 4c0 1-.8 1-.8 2"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18"/><path d="M12 3a14 14 0 0 1 0 18 14 14 0 0 1 0-18z"/>',
    "layers": '<path d="m12 3 9 5-9 5-9-5 9-5z"/><path d="m3 13 9 5 9-5"/><path d="m3 17 9 5 9-5"/>',
    "server": '<rect x="3" y="4" width="18" height="7" rx="1.5"/><rect x="3" y="13" width="18" height="7" rx="1.5"/><path d="M7 7.5h.01M7 16.5h.01"/>',
    "compass": '<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5 5-2z"/>',
    "pulse": '<path d="M3 12h4l2.5-6 4 12 2.5-6h5"/>',
    "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><path d="M16 4.6a3.5 3.5 0 0 1 0 6.8"/><path d="M17.5 14.4a6.5 6.5 0 0 1 4 5.6"/>',
    "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
    "magnet": '<path d="M6 4H2v8a10 10 0 0 0 20 0V4h-4v8a6 6 0 0 1-12 0V4z"/><path d="M2 8h4M18 8h4"/>',
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    "pin": '<path d="M12 21s7-5.3 7-11a7 7 0 1 0-14 0c0 5.7 7 11 7 11z"/><circle cx="12" cy="10" r="2.5"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',
    "chat": '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 21l1.9-5.4A8 8 0 1 1 21 12z"/>',
    "handshake": '<path d="m11 17 2 2a2.1 2.1 0 0 0 3-3"/><path d="m14 14 2.5 2.5a2.1 2.1 0 0 0 3-3l-4.2-4.2a2 2 0 0 1 0-2.8l1-1 5 5-4 4"/><path d="m3 12 4-4 2.5 2.5"/><path d="M6 8 3.5 10.5a2.1 2.1 0 0 0 3 3"/>',
    "shield-lock": '<path d="M12 3 5 6v5c0 4.4 3 8.5 7 10 4-1.5 7-5.6 7-10V6l-7-3z"/><rect x="9.5" y="11" width="5" height="4.5" rx="1"/><path d="M10.5 11V10a1.5 1.5 0 0 1 3 0v1"/>',
    "doc": '<path d="M6 3h8l4 4v14H6V3z"/><path d="M14 3v4h4"/><path d="M9 12h6M9 16h6"/>',
    "star": '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1-5.4-2.9-5.4 2.9 1-6.1L3.2 9.5l6.1-.9L12 3z"/>',
}
def icon(name, cls=""):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" class="%s">%s</svg>') % (cls, ICON_PATHS[name])

LOGO_MARK = '''<svg viewBox="0 0 60 60" width="36" height="36" fill="none" aria-hidden="true" class="brand-mark">
  <g stroke="#565a59" stroke-width="1.6">
    <path d="M30 30 13 13"/><path d="M30 30 46 15"/><path d="M30 30 53 34"/>
    <path d="M30 30 43 49"/><path d="M30 30 17 49"/><path d="M30 30 8 33"/>
  </g>
  <circle cx="30" cy="30" r="7" fill="#d9dadb" stroke="#565a59" stroke-width="1.6"/>
  <g>
    <circle cx="13" cy="13" r="5" fill="#e78d3c" stroke="#ffffff" stroke-width="1.2"/>
    <circle cx="46" cy="15" r="5" fill="#cf3a33" stroke="#ffffff" stroke-width="1.2"/>
    <circle cx="53" cy="34" r="5" fill="#cf3a33" stroke="#ffffff" stroke-width="1.2"/>
    <circle cx="43" cy="49" r="5" fill="#cf3a33" stroke="#ffffff" stroke-width="1.2"/>
    <circle cx="17" cy="49" r="5" fill="#3993c2" stroke="#ffffff" stroke-width="1.2"/>
    <circle cx="8" cy="33" r="5" fill="#e78d3c" stroke="#ffffff" stroke-width="1.2"/>
  </g>
</svg>'''

FAVICON = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">
  <rect width="32" height="32" rx="7" fill="#fbfbfa"/>
  <g stroke="#565a59" stroke-width="1.5">
    <path d="M16 16 8 8"/><path d="M16 16 24 8"/><path d="M16 16 28 17"/>
    <path d="M16 16 23 24"/><path d="M16 16 9 24"/><path d="M16 16 4 17"/>
  </g>
  <circle cx="16" cy="16" r="4" fill="#d9dadb" stroke="#565a59" stroke-width="1.5"/>
  <circle cx="8" cy="8" r="2.8" fill="#e78d3c"/>
  <circle cx="24" cy="8" r="2.8" fill="#cf3a33"/>
  <circle cx="28" cy="17" r="2.8" fill="#cf3a33"/>
  <circle cx="23" cy="24" r="2.8" fill="#cf3a33"/>
  <circle cx="9" cy="24" r="2.8" fill="#3993c2"/>
  <circle cx="4" cy="17" r="2.8" fill="#e78d3c"/>
</svg>'''

# hero art: licence-position "heat matrix"
def hero_art():
    cells = []
    hot = {(1,1),(2,0),(2,3),(3,2),(4,1),(4,4),(5,2)}
    warm = {(0,3),(3,0),(5,4),(1,2)}
    ok = {(0,0),(4,0),(5,0),(1,4),(2,4),(0,1)}
    for r in range(5):
        for c in range(6):
            if (c,r) in hot:
                fill, op = "var(--color-accent)", "0.92"
            elif (c,r) in warm:
                fill, op = "var(--color-accent-2)", "0.55"
            elif (c,r) in ok:
                fill, op = "var(--color-accent-3)", "0.38"
            else:
                fill, op = "currentColor", "0.10"
            cells.append(f'<rect x="{c*46}" y="{r*46}" width="34" height="34" rx="8" fill="{fill}" opacity="{op}"/>')
    return ('<svg viewBox="-6 -6 292 242" role="img" aria-label="Illustration of a licence risk matrix: a grid of deployment areas, some flagged">'
            + "".join(cells) +
            '<path d="M-2 96h282" stroke="var(--color-accent)" stroke-width="1.4" stroke-dasharray="5 6" opacity="0.6"/>'
            '<rect x="178" y="120" width="34" height="34" rx="8" fill="none" stroke="var(--color-accent)" stroke-width="2.4" transform="translate(20,0)"/>'
            '</svg>')

# ------------------------------------------------------------- i18n strings ----
T = {
 "en": {
  "nav": [("services", "Services"), ("licensing", "Licensing"), ("about", "About"), ("faq", "FAQ"), ("contact", "Contact")],
  "nav_home": "Home",
  "cta": "Book a discovery call",
  "cta_services": "Explore services",
  "theme_aria": "Toggle colour theme",
  "skip": "Skip to content",
  "footer_blurb": "Independent Oracle licensing and technology consulting, plus buyer-side NetSuite contract support.",
  "footer_services": "Services",
  "footer_company": "Company",
  "footer_contact": "Get in touch",
  "footer_lang_note": "This site is also available in <a href=\"%s\">Français</a>.",
  "rights": "All rights reserved.",
  "legal_line": "Independent. Bilingual. On your side.",
  "home": "Home",
  "services": "Services",
  "breadcrumb_sep": " / ",
  "about": "About",
  "cookies": "Cookies",
 },
 "fr": {
  "nav": [("services", "Services"), ("licensing", "Licences"), ("about", "À propos"), ("faq", "FAQ"), ("contact", "Contact")],
  "nav_home": "Accueil",
  "cta": "Réserver un appel découverte",
  "cta_services": "Explorer les services",
  "theme_aria": "Changer de thème",
  "skip": "Aller au contenu",
  "footer_blurb": "Conseils indépendants en licences et technologies Oracle, ainsi qu'en gestion des contrats NetSuite.",
  "footer_services": "Services",
  "footer_company": "Entreprise",
  "footer_contact": "Nous joindre",
  "footer_lang_note": "Ce site est aussi disponible en <a href=\"%s\">English</a>.",
  "rights": "Tous droits réservés.",
  "legal_line": "Indépendant. Bilingue. De votre côté.",
  "home": "Accueil",
  "services": "Services",
  "breadcrumb_sep": " / ",
  "about": "À propos",
  "cookies": "Témoins (cookies)",
 },
}

OLD_SERVICE_LINKS_REMOVED = True

# ------------------------------------------------------------- page data ----
PAGES = {}

PAGES["en:index"] = dict(
    path="index.html", lang="en", alt=("fr", "fr/index.html"),
    title="Akuiti — Independent Oracle Licensing & Technology Consulting",
    desc="Independent bilingual consulting in Montréal: Oracle licensing, audit defence and technology, plus buyer-side NetSuite contract management. No resale agenda.",
    og="assets/og-en.png", template="home",
)

PAGES["fr:index"] = dict(
    path="fr/index.html", lang="fr", alt=("en", "index.html"),
    title="Akuiti — Conseils indépendants en licences et technologies Oracle",
    desc="Conseils indépendants et bilingues à Montréal : licences et technologies Oracle, et gestion des contrats NetSuite côté acheteur. Aucun agenda de revente.",
    og="assets/og-fr.png", template="home",
)

SERVICES = [
 dict(key="licensing", num=1,
   en=dict(
     path="services/licensing/index.html", alt="fr:fr/services/licences/index.html",
     title="Oracle Licensing Services — Audits, ULAs & Compliance | Akuiti",
     desc="Independent Oracle licensing services: risk assessment, full licence assessment, audit playbook and defence, ULA negotiation and certification, Java licence reviews — plus Microsoft, SAP and IBM through partners.",
     eyebrow="Service 01 — Licensing", h1="Oracle licensing, mastered",
     lede="Compliance, audit defence, contract and support optimisation for your Oracle estate — cloud, on-premises or hybrid. Independent advice from specialists who have lived inside these contracts.",
     offerings=[
       ("search", "Licence risk assessment", "A short, focused review built on discussions of your products, deployments and licences. A fast, honest read of where you stand."),
       ("doc", "Licence assessment", "The full picture: detailed contract analysis, deployment analysis, gap analysis, risk evaluation — and an optimisation roadmap you can act on."),
       ("book", "Audit playbook", "A customised method for taking control of an audit before it starts — built around your organisation, licences and deployments."),
       ("shield", "Audit defence", "When Oracle decides to audit you, you need expert advice and assistance. We run the process with you, from first letter to final resolution."),
       ("cycle", "ULA services", "Negotiation of Unlimited License Agreements, and preparation of your exit or certification — so a ULA never becomes a trap."),
       ("cup", "Java licensing", "Understanding the complexities of Java licensing, reviewing your actual requirements, and building a customised roadmap to reduce cost."),
       ("globe", "Beyond Oracle", "Through partners, Akuiti covers Microsoft, SAP and IBM licensing — your entire IT footprint, one coordinated position."),
     ],
     deliver_title="What lands on your desk",
     deliver=[
       "A defensible licence position, fully documented",
       "A risk register with severity and remediation options",
       "Audit-response worksheets your team can actually run",
       "Cost models for renewals, migrations and cloud options",
       "Negotiation briefing and hands-on support",
       "An executive summary your board can read in ten minutes",
     ],
     when_title="When clients call us",
     when=["An audit letter has just arrived", "A renewal or true-up is approaching", "A ULA is nearing its exit window", "An acquisition, divestiture or carve-out is in motion", "A cloud migration is being planned", "Java usage has become a question, not a fact"],
     closing_h="The first conversation costs nothing but time",
     closing_p="Tell us the situation — an audit letter, a renewal, a nagging doubt. We'll give you an honest first read and a sensible next step, whether or not that step involves us.",
     faq_teaser=None,
   ),
   fr=dict(
     path="fr/services/licences/index.html", alt="en:services/licensing/index.html",
     title="Services de licences Oracle — audits, ULA et conformité | Akuiti",
     desc="Services de licences Oracle indépendants : évaluation des risques, évaluation complète des licences, manuel d'audit et défense, négociation et certification ULA, révision des licences Java — plus Microsoft, SAP et IBM par des partenaires.",
     eyebrow="Service 01 — Licences", h1="Licences Oracle, maîtrisées",
     lede="Conformité, défense d'audit, optimisation des contrats et du soutien — pour votre environnement Oracle, infonuagique, sur place ou hybride. Des conseils indépendants de spécialistes qui ont vécu à l'intérieur de ces contrats.",
     offerings=[
       ("search", "Évaluation des risques de licences", "Une révision courte et ciblée, fondée sur vos produits, vos déploiements et vos licences. Un état des lieux rapide et honnête."),
       ("doc", "Évaluation des licences", "Le portrait complet : analyse détaillée des contrats et des déploiements, analyse des écarts, évaluation des risques — et une feuille de route d'optimisation concrète."),
       ("book", "Manuel d'audit", "Une méthode sur mesure pour reprendre le contrôle d'un audit avant qu'il commence — bâtie autour de votre organisation, vos licences et vos déploiements."),
       ("shield", "Défense d'audit", "Quand Oracle décide de vous auditer, il faut des conseils et un appui d'experts. Nous menons le processus avec vous, de la première lettre à la résolution finale."),
       ("cycle", "Services ULA", "Négociation d'ententes de licences illimitées (ULA) et préparation de votre sortie ou certification — pour qu'une ULA ne devienne jamais un piège."),
       ("cup", "Licences Java", "Comprendre les complexités des licences Java, réviser vos besoins réels et bâtir une feuille de route sur mesure pour réduire les coûts."),
       ("globe", "Au-delà d'Oracle", "Par des partenariats, Akuiti couvre les licences Microsoft, SAP et IBM — l'ensemble de votre parc TI, une position coordonnée."),
     ],
     deliver_title="Ce qui atterrit sur votre bureau",
     deliver=[
       "Une position de licences défendable, documentée",
       "Un registre des risques avec gravité et options d'atténuation",
       "Des feuilles de travail pour votre réponse à l'audit — utilisables par votre équipe",
       "Des modèles de coûts pour renouvellements, migrations et options infonuagiques",
       "Un briefing de négociation et un appui concret",
       "Un résumé exécutif lisible en dix minutes",
     ],
     when_title="Quand les clients nous appellent",
     when=["Une lettre d'audit vient d'arriver", "Un renouvellement ou true-up approche", "Une ULA approche sa fenêtre de sortie", "Une acquisition, cession ou carve-out est en mouvement", "Une migration infonuagique se planifie", "L'usage de Java est devenu une question, pas un fait"],
     closing_h="La première conversation ne coûte que du temps",
     closing_p="Racontez-nous la situation — une lettre d'audit, un renouvellement, un doute persistant. Nous vous donnerons une première lecture honnête et une prochaine étape sensée, qu'elle nous implique ou non.",
     faq_teaser=None,
   ),
 ),
 dict(key="technology", num=2,
   en=dict(
     path="services/technology/index.html", alt="fr:fr/services/technologies/index.html",
     title="Oracle Technology & Architecture — APEX, WebLogic, Middleware | Akuiti",
     desc="Oracle technology consulting: APEX application development and maintenance, WebLogic installation, configuration, optimisation and patching, middleware architecture, disaster recovery, migrations and monitoring.",
     eyebrow="Service 02 — Technology", h1="Oracle technology & architecture",
     lede="Deep hands-on expertise across the Oracle stack — from APEX applications to WebLogic estates, and the architecture decisions around them.",
     offerings=[
       ("layers", "APEX development", "New application development, maintenance and modernisation of existing APEX applications — built to be handed over to your team."),
       ("server", "WebLogic expertise", "Installation, configuration, optimisation and patching of WebLogic and Fusion Middleware estates, done properly the first time."),
       ("compass", "Architecture services", "Middleware architecture, disaster recovery design, migrations and product roadmaps — decisions made once, correctly."),
       ("pulse", "Monitoring & operations", "Implementation and optimisation of monitoring and alerting tools that keep estates quiet, and wake the right people when they aren't."),
     ],
     deliver_title="What we build and hand over",
     deliver=[
       "Applications and environments your team can operate without us",
       "Architecture decision records — the why, not just the what",
       "Documented, repeatable build and patch procedures",
       "Monitoring that distinguishes noise from signal",
       "Runbooks and knowledge transfer as standard deliverables",
     ],
     when_title="When clients call us",
     when=["An APEX app needs building — or rescuing", "WebLogic estates have drifted from best practice", "A migration or DR project needs a plan", "Monitoring fatigue has set in", "An architecture needs an independent review"],
     closing_h="Technology questions welcome",
     closing_p="From a stuck patch cycle to a full middleware redesign, start with a conversation. We'll tell you plainly what we'd do — and whether you need us to do it.",
   ),
   fr=dict(
     path="fr/services/technologies/index.html", alt="en:services/technology/index.html",
     title="Technologies et architecture Oracle — APEX, WebLogic, middleware | Akuiti",
     desc="Conseils en technologies Oracle : développement et maintenance d'applications APEX, installation, configuration, optimisation et correctifs WebLogic, architecture middleware, reprise après sinistre, migrations et surveillance.",
     eyebrow="Service 02 — Technologies", h1="Technologies et architecture Oracle",
     lede="Une expertise concrète de toute la pile Oracle — des applications APEX aux environnements WebLogic, en passant par les décisions d'architecture qui les entourent.",
     offerings=[
       ("layers", "Développement APEX", "Développement de nouvelles applications, maintenance et modernisation d'applications APEX existantes — conçues pour être remises à votre équipe."),
       ("server", "Expertise WebLogic", "Installation, configuration, optimisation et application de correctifs pour WebLogic et Fusion Middleware — bien fait, dès la première fois."),
       ("compass", "Services d'architecture", "Architecture middleware, conception de reprise après sinistre, migrations et feuilles de route produits — des décisions prises une fois, correctement."),
       ("pulse", "Surveillance et opérations", "Implantation et optimisation d'outils de surveillance et d'alerte qui gardent les environnements calmes — et qui réveillent les bonnes personnes sinon."),
     ],
     deliver_title="Ce que nous bâtissons et remettons",
     deliver=[
       "Des applications et des environnements que votre équipe peut opérer sans nous",
       "Des dossiers de décisions d'architecture — le pourquoi, pas juste le quoi",
       "Des procédures de déploiement et de correctifs documentées et répétables",
       "Une surveillance qui distingue le bruit du signal",
       "Des guides d'exploitation et transfert de connaissances, systématiquement",
     ],
     when_title="Quand les clients nous appellent",
     when=["Une application APEX à bâtir — ou à sauver", "Des environnements WebLogic ont dérivé des bonnes pratiques", "Un projet de migration ou de PRA a besoin d'un plan", "La fatigue de surveillance s'est installée", "Une architecture a besoin d'une révision indépendante"],
     closing_h="Questions technologiques bienvenues",
     closing_p="D'un cycle de correctifs bloqué à une refonte complète du middleware, tout commence par une conversation. Nous vous dirons franchement ce que nous ferions — et si vous avez besoin de nous pour le faire.",
   ),
 ),
 dict(key="management", num=3,
   en=dict(
     path="services/management/index.html", alt="fr:fr/services/gestion/index.html",
     title="Team, Project & Practice Management | Akuiti",
     desc="Project and product delivery, team management, and the design of consulting practices — including the tools that make them run. Leadership on demand for Oracle and IT organisations.",
     eyebrow="Service 03 — Leadership", h1="Team, project & practice management",
     lede="Sometimes what's missing isn't expertise — it's the leadership to organise it. We provide project and practice management that makes technical teams deliver.",
     offerings=[
       ("target", "Project & product delivery", "Project management and product development for technical initiatives — scoped honestly, tracked transparently, delivered."),
       ("users", "Team leadership", "Team management for technical organisations: clear roles, honest feedback, and momentum that survives the busy weeks."),
       ("compass", "Practice design", "Creation and optimisation of consulting practices — including implementing the tools, templates and cadences that make them run."),
     ],
     deliver_title="What good looks like",
     deliver=[
       "Plans your team actually updates",
       "Status reporting executives actually read",
       "Practice playbooks, templates and tooling",
       "A delivery rhythm that outlives the engagement",
     ],
     when_title="When clients call us",
     when=["A technical project has stalled", "A team needs structure, not supervision", "An internal consulting practice is being built", "Delivery needs to get back on the rails"],
     closing_h="Leadership on demand",
     closing_p="Interim or long-term, embedded or advisory — tell us what the team needs and we'll tell you honestly whether we're the right fit.",
   ),
   fr=dict(
     path="fr/services/gestion/index.html", alt="en:services/management/index.html",
     title="Gestion d'équipes, de projets et de pratiques | Akuiti",
     desc="Livraison de projets et de produits, gestion d'équipes et conception de pratiques-conseils — y compris les outils qui les font tourner. Du leadership à la demande pour les organisations Oracle et TI.",
     eyebrow="Service 03 — Leadership", h1="Gestion d'équipes, de projets et de pratiques",
     lede="Parfois, ce qui manque n'est pas l'expertise — c'est le leadership pour l'organiser. Nous offrons une gestion de projets et de pratiques qui fait livrer les équipes techniques.",
     offerings=[
       ("target", "Livraison de projets et de produits", "Gestion de projets et développement de produits pour des initiatives techniques — portée honnête, suivi transparent, livraison au rendez-vous."),
       ("users", "Leadership d'équipe", "Gestion d'équipes pour organisations techniques : rôles clairs, rétroaction honnête et élan qui survit aux semaines chargées."),
       ("compass", "Conception de pratiques", "Création et optimisation de pratiques de conseil — y compris l'implantation des outils, gabarits et cadences qui les font tourner."),
     ],
     deliver_title="À quoi ressemble le travail bien fait",
     deliver=[
       "Des plans que votre équipe met vraiment à jour",
       "Des rapports d'état que les dirigeants lisent vraiment",
       "Des guides de pratique, gabarits et outillage",
       "Un rythme de livraison qui survit au mandat",
     ],
     when_title="Quand les clients nous appellent",
     when=["Un projet technique est à l'arrêt", "Une équipe a besoin de structure, pas de supervision", "Une pratique-conseils interne se construit", "La livraison doit repartir sur les rails"],
     closing_h="Du leadership à la demande",
     closing_p="Intérimaire ou à long terme, intégré ou à titre consultatif — dites-nous ce dont l'équipe a besoin et nous vous dirons honnêtement si nous sommes le bon choix.",
   ),
 ),
 dict(key="talent", num=4,
   en=dict(
     path="services/talent/index.html", alt="fr:fr/services/talents/index.html",
     title="Recruitment & Resourcing — Specialized Oracle Talent | Akuiti",
     desc="Recruitment and resource placement for specialized Oracle and IT roles: permanent, contract, full-time or part-time — with in-house expertise and partnerships behind every placement.",
     eyebrow="Service 04 — Talent", h1="Recruitment & resourcing",
     lede="Specialized Oracle talent is hard to find and harder to vet. We place it — permanent or contract — and we know what good looks like, because we do the work ourselves.",
     offerings=[
       ("handshake", "Permanent placement", "Full-time placement of specialized Oracle and IT professionals, vetted by people who have done the job."),
       ("magnet", "Contract & part-time", "Contract and part-time resourcing, tailored to your needs — for projects, backfill or expertise gaps."),
       ("star", "Specialized vetting", "In-house expertise and partnerships that let us evaluate candidates on substance, not keywords."),
     ],
     deliver_title="How we work",
     deliver=[
       "A real conversation about the role before any search",
       "Shortlists measured in quality, not quantity",
       "Candidates we would happily work beside ourselves",
     ],
     when_title="When clients call us",
     when=["A specialized role has sat open too long", "A project needs skills you don't have in-house", "Contract coverage is needed for parental leave or peak load"],
     closing_h="Hiring — or looking?",
     closing_p="For employers: tell us about the role. For candidates: we're always looking for exceptional talent — write to <a href=\"mailto:jobs@akuiti.ca\">jobs@akuiti.ca</a>.",
   ),
   fr=dict(
     path="fr/services/talents/index.html", alt="en:services/talent/index.html",
     title="Recrutement et dotation — talents Oracle spécialisés | Akuiti",
     desc="Recrutement et placement de ressources pour des rôles Oracle et TI spécialisés : permanent, contractuel, temps plein ou partiel — avec une expertise interne et des partenariats derrière chaque placement.",
     eyebrow="Service 04 — Talents", h1="Recrutement et dotation",
     lede="Les talents Oracle spécialisés sont difficiles à trouver et plus encore à évaluer. Nous les plaçons — permanent ou contractuel — et nous savons à quoi ressemble l'excellence, parce que nous faisons le travail nous-mêmes.",
     offerings=[
       ("handshake", "Placement permanent", "Placement à temps plein de professionnels Oracle et TI spécialisés, évalués par des gens qui ont fait ce métier."),
       ("magnet", "Contrat et temps partiel", "Dotation contractuelle et à temps partiel, adaptée à vos besoins — pour des projets, du remplacement ou des lacunes d'expertise."),
       ("star", "Évaluation spécialisée", "Une expertise interne et des partenariats qui nous permettent d'évaluer les candidats sur le fond, pas sur les mots-clés."),
     ],
     deliver_title="Notre façon de travailler",
     deliver=[
       "Une vraie conversation sur le rôle avant toute recherche",
       "Des listes courtes mesurées en qualité, pas en quantité",
       "Des candidats avec qui nous serions heureux de travailler nous-mêmes",
     ],
     when_title="Quand les clients nous appellent",
     when=["Un rôle spécialisé est vacant depuis trop longtemps", "Un projet exige des compétences absentes de votre équipe", "Une couverture contractuelle est requise pour un congé parental ou un pic de charge"],
     closing_h="Vous embauchez — ou en recherche?",
     closing_p="Pour les employeurs : parlez-nous du rôle. Pour les candidats : nous cherchons toujours des talents exceptionnels — écrivez à <a href=\"mailto:jobs@akuiti.ca\">jobs@akuiti.ca</a>.",
   ),
 ),
 dict(key="netsuite", num=5,
   en=dict(
     path="services/netsuite/index.html", alt="fr:fr/services/netsuite/index.html",
     title="NetSuite Contract Management — Purchasing, Renewals & Exit | Akuiti",
     desc="Independent NetSuite contract management: purchasing support, renewal planning and contract termination or non-renewal, based on your signed terms.",
     eyebrow="Service 05 — NetSuite", h1="NetSuite contract management",
     lede="Buying NetSuite, approaching a renewal or planning an exit? We help you understand the commercial commitments, prepare your options and negotiate from your side of the table.",
     offerings=[
       ("book", "Purchasing & negotiation", "Review proposed order forms, subscription scope, quantities, add-ons and commercial assumptions before you commit. Build a clear buying position and a practical negotiation brief."),
       ("cycle", "Renewals & optimisation", "Map your actual use against what you have ordered, examine renewal pricing and upcoming dates, and prepare alternatives before the decision window closes."),
       ("doc", "Termination & non-renewal", "Review the signed agreement for notice, exit and data-transition requirements; plan the steps and evidence for a timely non-renewal or termination. We coordinate with your legal counsel on legal interpretation."),
     ],
     deliver_title="What you can take to the table",
     deliver=[
       "A contract and order-form inventory with key dates and obligations",
       "A purchasing or renewal options model grounded in actual needs",
       "A negotiation brief with priorities, questions and trade-offs",
       "A notice and transition checklist for a potential exit",
       "A decision memo your procurement, IT and legal teams can use together",
     ],
     when_title="When to bring us in",
     when=[
       "You are evaluating a first NetSuite order or expansion",
       "Your renewal window is approaching and costs or scope are unclear",
       "You want to reduce unused subscriptions or renegotiate terms",
       "You are considering non-renewal, termination or a platform change",
     ],
     closing_h="Make the next contract decision deliberately",
     closing_p="Share the agreement, order forms and your timeline. We will help you frame the commercial choices; any termination rights depend on your signed terms and should be reviewed with counsel.",
   ),
   fr=dict(
     path="fr/services/netsuite/index.html", alt="en:services/netsuite/index.html",
     title="Gestion des contrats NetSuite — achat, renouvellement et résiliation | Akuiti",
     desc="Conseils indépendants pour les contrats NetSuite : achat, renouvellement, non-renouvellement et résiliation selon les modalités de vos ententes signées.",
     eyebrow="Service 05 — NetSuite", h1="Gestion des contrats NetSuite",
     lede="Vous achetez NetSuite, approchez d'un renouvellement ou envisagez une sortie ? Nous vous aidons à comprendre vos engagements commerciaux, à préparer vos options et à négocier de votre côté de la table.",
     offerings=[
       ("book", "Achat et négociation", "Examiner les bons de commande proposés, la portée des abonnements, les quantités, les modules et les hypothèses commerciales avant de vous engager. Préparer une position d'achat claire et un dossier de négociation."),
       ("cycle", "Renouvellements et optimisation", "Comparer l'utilisation réelle aux services commandés, analyser les prix de renouvellement et les échéances, puis préparer des solutions avant la fin de la période de décision."),
       ("doc", "Résiliation et non-renouvellement", "Vérifier dans l'entente signée les exigences d'avis, de sortie et de transition des données ; planifier les étapes et les preuves d'un non-renouvellement ou d'une résiliation dans les délais. Nous collaborons avec vos conseillers juridiques pour l'interprétation du droit."),
     ],
     deliver_title="Ce que vous apportez à la table",
     deliver=[
       "Un inventaire des ententes et bons de commande avec dates et obligations clés",
       "Un modèle d'options d'achat ou de renouvellement fondé sur vos besoins réels",
       "Un dossier de négociation avec priorités, questions et compromis",
       "Une liste de vérification des avis et de la transition pour une sortie éventuelle",
       "Une note de décision commune aux équipes d'approvisionnement, TI et juridiques",
     ],
     when_title="Quand faire appel à nous",
     when=[
       "Vous évaluez un premier achat NetSuite ou un ajout de services",
       "Le renouvellement approche et les coûts ou la portée restent flous",
       "Vous voulez réduire des abonnements inutilisés ou renégocier les modalités",
       "Vous envisagez un non-renouvellement, une résiliation ou un changement de plateforme",
     ],
     closing_h="Décidez de la suite en connaissance de cause",
     closing_p="Partagez l'entente, les bons de commande et votre échéancier. Nous vous aiderons à cadrer les choix commerciaux ; tout droit de résiliation dépend des modalités signées et devrait être validé avec vos conseillers juridiques.",
   ),
 ),
]

FAQ = {
 "en": [
  ("We just received an Oracle audit letter. What should we do first?",
   "Don't panic, and don't sign anything yet. The first 30 days matter: acknowledge the letter, control the flow of data, and get an independent read of your real exposure before the first call with the auditors. A short licence risk assessment is usually the right first move — it tells you what the auditors are likely to find before they find it."),
  ("What does an Oracle licence assessment include?",
   "Your entitlements (contracts, orders, support history), your deployments (what's installed and actually used — including the tricky parts like options and management packs), a gap analysis between the two, a risk evaluation, and a prioritised optimisation roadmap. The output is a defensible position, documented."),
  ("Are you an Oracle partner?",
   "No. Akuiti is not an Oracle partner and does not resell Oracle products or services. Our advice carries no sales agenda — which is exactly what you want in licensing matters."),
  ("What is a ULA, and what happens at certification?",
   "An Unlimited License Agreement lets you deploy certain products without counting licences. The trap is the exit: at certification, anything outside the agreed product list can need re-licensing. We negotiate ULAs and prepare certifications so that what you walk away with is what you actually use."),
  ("How is Java licensed today?",
   "Java licensing has shifted repeatedly — subscription models, employee-based metrics, and rules that catch organisations simply running Java in production. A review maps your actual usage to the current models and produces a cost-reduction roadmap."),
  ("Do you work with cloud deployments (OCI, AWS, Azure)?",
   "Yes. Licence rules differ across OCI, AWS and Azure — some deployment patterns are fine, others create real exposure. We assess cloud designs before you commit, and cloud migration is one of the most common triggers for a licensing review."),
  ("Can you help during a divestiture or carve-out?",
   "Yes — transitional arrangements and carve-outs are specialised work. Licence entitlements don't always follow assets, and getting separation agreements right requires both licensing and technical fluency."),
  ("What do engagements look like — fees and duration?",
   "Most engagements start with a free discovery call, then a fixed-scope assessment. Larger defence and negotiation mandates run on a defined retainer. You always know the fee and the deliverable before work begins."),
  ("Which languages do you deliver in?",
   "Both. Consulting, deliverables and support in English or French — and bilingual documents when your teams are."),
  ("Do you cover vendors other than Oracle?",
   "Yes, through partner experts in Microsoft, SAP and IBM licensing — one coordinated position across your whole estate."),
 ],
 "fr": [
  ("Nous venons de recevoir une lettre d'audit d'Oracle. Que faire d'abord ?",
   "Ne paniquez pas et ne signez rien. Les 30 premiers jours comptent : accusez réception, contrôlez le flux de données et obtenez une lecture indépendante de votre exposition réelle avant le premier appel avec les auditeurs. Une courte évaluation des risques de licences est habituellement le bon premier pas — elle vous dit ce que les auditeurs risquent de trouver avant qu'ils ne le trouvent."),
  ("Que comprend une évaluation des licences Oracle ?",
   "Vos droits (contrats, commandes, historique de soutien), vos déploiements (ce qui est installé et réellement utilisé — y compris les subtilités comme les options et les management packs), une analyse des écarts entre les deux, une évaluation des risques et une feuille de route d'optimisation priorisée. Le résultat : une position défendable, documentée."),
  ("Êtes-vous partenaire d'Oracle ?",
   "Non. Akuiti n'est ni partenaire d'Oracle ni revendeur de produits ou services Oracle. Nos conseils ne portent aucun agenda de vente — exactement ce qu'il faut en matière de licences."),
  ("Qu'est-ce qu'une ULA et que se passe-t-il à la certification ?",
   "Une entente de licence illimitée (ULA) permet de déployer certains produits sans compter les licences. Le piège est la sortie : lors de la certification, tout ce qui se trouve hors de la liste de produits convenue peut devoir être relicencié. Nous négocions les ULA et préparons les certifications pour que ce que vous conservez soit ce que vous utilisez vraiment."),
  ("Comment Java est-il licencié aujourd'hui ?",
   "Les règles de licence Java ont changé à plusieurs reprises — modèles d'abonnement, métriques par employé et règles qui touchent les organisations qui font simplement tourner Java en production. Une révision associe votre usage réel aux modèles actuels et produit une feuille de route de réduction des coûts."),
  ("Travaillez-vous avec les déploiements infonuagiques (OCI, AWS, Azure) ?",
   "Oui. Les règles de licence diffèrent selon OCI, AWS et Azure — certaines configurations vont bien, d'autres créent une exposition réelle. Nous évaluons les conceptions infonuagiques avant votre engagement, et la migration infonuagique est l'un des déclencheurs les plus fréquents de révision des licences."),
  ("Pouvez-vous nous aider lors d'une cession ou d'un carve-out ?",
   "Oui — les arrangements transitoires et les carve-outs sont un travail spécialisé. Les droits de licence ne suivent pas toujours les actifs, et bien structurer les ententes de séparation exige une double aisance : licences et technique."),
  ("À quoi ressemblent les mandats — honoraires et durée ?",
   "La plupart des mandats commencent par un appel découverte gratuit, puis une évaluation à portée fixe. Les mandats plus importants de défense et de négociation se font sous réserve définie. Vous connaissez toujours les honoraires et le livrable avant le début des travaux."),
  ("Dans quelles langues livrez-vous ?",
   "Les deux. Conseils, livrables et soutien en français ou en anglais — et des documents bilingues quand vos équipes le sont."),
  ("Couvrez-vous d'autres éditeurs qu'Oracle ?",
   "Oui, par des experts partenaires en licences Microsoft, SAP et IBM — une position coordonnée pour tout votre parc."),
 ],
}

ABOUT = {
 "en": dict(
   path="about/index.html", alt="fr:fr/a-propos/index.html",
   title="About Akuiti — Independent Oracle Consulting in Montréal",
   desc="Akuiti is an independent IT consulting firm in Montréal, Québec — specialised in Oracle licensing and Oracle technology. Independent, senior, bilingual. Not an Oracle partner.",
   eyebrow="About", h1="Independence is the service",
   lede="Akuiti is an independent IT consulting firm based in Montréal, Québec. We provide highly specialised consulting in Oracle licensing and Oracle technology to a variety of clients — enterprises, public-sector organisations, and the advisors who serve them.",
   story_h="Why we exist",
   story_p1="Most licensing advice comes bundled with a sales interest: partners who earn when you buy more, resellers whose margin depends on your renewal, consultants whose firm resells the very products they're advising you on. The result is advice that bends, quietly, toward procurement.",
   story_p2="Akuiti was built to be the other kind of advisor. We are not an Oracle partner. We do not resell Oracle products or services. When we tell you a licence position is defensible, or that a ULA exit should be delayed, or that you need less than you were quoted — there is nothing behind that advice but the analysis.",
   story_p3="We pair that independence with genuine depth: licensing work that understands the technology underneath, and technology work that understands the licence consequences. The two disciplines rarely live in the same firm. They should.",
   proof_title="How we work",
   proofs=[
     ("shield-lock", "Independent by design", "Not an Oracle partner. No products to resell, no quotas behind the advice."),
     ("star", "Senior-only", "You get the specialist — not a junior team carrying the specialist's name."),
     ("chat", "Bilingual", "English and French: consulting, deliverables and support in both."),
     ("doc", "Practical deliverables", "Worksheets, scripts and reports your team can run without us."),
     ("layers", "Full-stack Oracle", "Licensing and audit defence, plus the database and middleware beneath it."),
     ("pin", "Montréal-based", "Remote-first, on-site when needed, working across time zones."),
   ],
   how_h="The working model",
   how=[
     "Clear scope before work begins — you know the fee and the deliverable",
     "Fixed-fee options for assessments and playbooks",
     "Confidential by default; NDAs welcome",
     "Deliverables designed to be handed over, not held hostage",
   ],
   close_h="The measure of the firm",
   close_p="A client once summed it up better than we could: “You're the only advisor at this table who doesn't get paid more if we buy more.” That's the whole idea.",
 ),
 "fr": dict(
   path="fr/a-propos/index.html", alt="en:about/index.html",
   title="À propos d'Akuiti — conseils Oracle indépendants à Montréal",
   desc="Akuiti est un cabinet de conseils TI indépendant basé à Montréal, Québec — spécialisé en licences et technologies Oracle. Indépendant, senior, bilingue. Ni partenaire d'Oracle.",
   eyebrow="À propos", h1="L'indépendance, c'est le service",
   lede="Akuiti est un cabinet de conseils TI indépendant basé à Montréal, au Québec. Nous offrons des services-conseils hautement spécialisés en licences et technologies Oracle à une variété de clients — entreprises, organisations du secteur public et leurs conseillers.",
   story_h="Pourquoi nous existons",
   story_p1="La plupart des conseils en licences arrivent avec un intérêt de vente : des partenaires qui gagnent quand vous achetez davantage, des revendeurs dont la marge dépend de votre renouvellement, des conseillers dont la firme revend les très produits sur lesquels ils vous conseillent. Résultat : des conseils qui pencent, discrètement, vers l'achat.",
   story_p2="Akuiti a été bâti pour être l'autre genre de conseiller. Nous ne sommes pas un partenaire d'Oracle. Nous ne revendons ni produits ni services Oracle. Quand nous vous disons qu'une position de licences est défendable, qu'une sortie d'ULA devrait attendre, ou que vous avez besoin de moins qu'on vous l'a coté — il n'y a rien derrière ce conseil que l'analyse.",
   story_p3="Nous joignons cette indépendance à une vraie profondeur : un travail de licences qui comprend la technologie dessous, et un travail technologique qui comprend les conséquences sur les licences. Les deux disciplines cohabitent rarement dans le même cabinet. Elles devraient.",
   proof_title="Notre façon de travailler",
   proofs=[
     ("shield-lock", "Indépendant par conception", "Ni partenaire d'Oracle ni revendeur. Aucun produit à vendre derrière nos conseils."),
     ("star", "Senior d'office", "Vous avez le spécialiste — pas une équipe junior portant son nom."),
     ("chat", "Bilingue", "Français et anglais : conseils, livrables et soutien dans les deux langues."),
     ("doc", "Livrables pratiques", "Des feuilles de travail, scripts et rapports utilisables par votre équipe, sans nous."),
     ("layers", "Oracle de bout en bout", "Licences et défense d'audit, plus la base de données et le middleware dessous."),
     ("pin", "Basé à Montréal", "À distance d'abord, sur place au besoin, à travers les fuseaux horaires."),
   ],
   how_h="Le modèle de travail",
   how=[
     "Une portée claire avant le début des travaux — vous connaissez les honoraires et le livrable",
     "Des options à honoraires fixes pour les évaluations et les manuels",
     "Confidentiel par défaut; ententes de confidentialité bienvenues",
     "Des livrables conçus pour être remis, pas retenus en otage",
   ],
   close_h="La mesure du cabinet",
   close_p="Un client l'a résumé mieux que nous : « Vous êtes le seul conseiller à cette table qui n'est pas payé davantage si nous achetons davantage. » Toute l'idée est là.",
 ),
}

# ------------------------------------------------------------- JSON-LD ----

def esc(s):
    return html_mod.escape(s, quote=True)


def org_jsonld(lang):
    return {
        "@context": "https://schema.org",
        "@type": "ProfessionalService",
        "@id": DOMAIN + "/#organization",
        "name": "Akuiti" + (" Conseils" if lang == "fr" else ""),
        "alternateName": "Akuiti Conseils" if lang == "fr" else "Akuiti Consulting",
        "url": DOMAIN + ("/fr/" if lang == "fr" else "/"),
        "logo": DOMAIN + "/assets/favicon.svg",
        "image": DOMAIN + "/assets/og-en.png",
        "description": ("Cabinet de conseils TI indépendant spécialisé en licences et technologies Oracle : conformité, défense d'audit, ULA, Java, architecture. Ni partenaire ni revendeur d'Oracle."
                        if lang == "fr" else
                        "Independent IT consulting firm specialised in Oracle licensing and technology: compliance, audit defence, ULA, Java, architecture. Not an Oracle partner or reseller."),
        "email": EMAIL_GENERAL,
        "address": {"@type": "PostalAddress", "addressLocality": "Montréal", "addressRegion": "QC", "addressCountry": "CA"},
        "areaServed": ["Canada", "North America", "Europe"],
        "knowsLanguage": ["en", "fr"],
        "knowsAbout": ["Oracle licensing", "Oracle audit defence", "Unlimited License Agreements", "Java licensing", "Oracle Database", "WebLogic", "Oracle APEX", "Fusion Middleware", "cloud licensing"],
        "disambiguatingDescription": ("Akuiti n'est pas un partenaire d'Oracle et ne revend pas de produits ou services Oracle." if lang == "fr" else "Akuiti is not an Oracle partner and does not resell Oracle products or services."),
        "inLanguage": lang,
    }


def breadcrumb_jsonld(trail):
    items = []
    for i, (label, path) in enumerate(trail, 1):
        items.append({
            "@type": "ListItem",
            "position": i,
            "name": label,
            "item": DOMAIN + "/" + path,
        })
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}


def service_jsonld(name, desc, lang, path):
    return {
        "@context": "https://schema.org",
        "@type": "Service",
        "name": name,
        "description": desc,
        "provider": {"@id": DOMAIN + "/#organization"},
        "areaServed": ["Canada", "North America", "Europe"],
        "inLanguage": lang,
        "url": DOMAIN + "/" + path,
    }


def faq_jsonld(pairs):
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in pairs
        ],
    }


# ------------------------------------------------------------- rendering ----
import posixpath

LANG = {
  "en": {"home": "", "services": "services/", "licensing": "services/licensing/",
         "technology": "services/technology/", "management": "services/management/",
         "talent": "services/talent/", "netsuite": "services/netsuite/",
         "about": "about/", "faq": "faq/", "contact": "contact/",
         "cookies": "cookies/"},
  "fr": {"home": "fr/", "services": "fr/services/", "licensing": "fr/services/licences/",
         "technology": "fr/services/technologies/", "management": "fr/services/gestion/",
         "talent": "fr/services/talents/", "netsuite": "fr/services/netsuite/",
         "about": "fr/a-propos/", "faq": "fr/faq/", "contact": "fr/contact/",
         "cookies": "fr/cookies/"},
}

SERVICE_LINK_KEYS = {
  "en": [("licensing", "Oracle Licensing Services"), ("technology", "Oracle Technology & Architecture"),
         ("management", "Team, Project & Practice Management"), ("talent", "Recruitment & Resourcing"),
         ("netsuite", "NetSuite Contract Management")],
  "fr": [("licensing", "Services de licences Oracle"), ("technology", "Technologies et architecture Oracle"),
         ("management", "Gestion d'équipes, de projets et de pratiques"), ("talent", "Recrutement et dotation"),
         ("netsuite", "Gestion des contrats NetSuite")],
}


def own_root(path):
    return path[:-len("index.html")] if path.endswith("index.html") else path


def clean_url(p):
    """Directory-style absolute URL fragment: strip any trailing index.html."""
    if p.endswith("index.html"):
        return p[: -len("index.html")]
    return p


def rlink(cur_dir, target):
    """Relative href from the current page directory to a root-relative target.

    Directory targets link to their explicit index.html so the site works on
    hosts that don't resolve directory indexes."""
    t = target if target else "."
    if cur_dir:
        rel = posixpath.relpath(t, cur_dir)
    else:
        rel = t if target else "./"
    if not target or target.endswith("/"):
        return rel.rstrip("/") + "/index.html"
    return rel + "/"


def page_ctx(path, lang, alt):
    alt_lang, alt_path = alt
    alt_root = own_root(alt_path)
    dirn = posixpath.dirname(path)
    d = dict(lang=lang, path=path, dirn=dirn, alt_lang=alt_lang, alt_root=alt_root,
             own=own_root(path), L=LANG[lang])
    d["r"] = lambda t, _d=dirn: rlink(_d, t)
    d["ast"] = rlink(dirn, "assets")
    return d


def build_head(page, d):
    lang = page["lang"]
    path = page["path"]
    url = DOMAIN + "/" + clean_url(path)
    alt_url = DOMAIN + "/" + clean_url(d["alt_root"])
    og_img = DOMAIN + "/" + page.get("og", "assets/og-en.png")
    o = []
    o.append('<title>%s</title>' % page["title"])
    o.append('<meta name="description" content="%s">' % esc(page["desc"]))
    o.append('<link rel="canonical" href="%s">' % url)
    o.append('<link rel="alternate" hreflang="en" href="%s">' % (alt_url if d["alt_lang"] == "en" else url))
    o.append('<link rel="alternate" hreflang="fr" href="%s">' % (alt_url if d["alt_lang"] == "fr" else url))
    o.append('<link rel="alternate" hreflang="x-default" href="%s/">' % DOMAIN)
    o.append('<meta property="og:type" content="website">')
    o.append('<meta property="og:site_name" content="Akuiti">')
    o.append('<meta property="og:title" content="%s">' % esc(page["title"]))
    o.append('<meta property="og:description" content="%s">' % esc(page["desc"]))
    o.append('<meta property="og:url" content="%s">' % url)
    o.append('<meta property="og:image" content="%s">' % og_img)
    o.append('<meta property="og:locale" content="%s">' % ("fr_CA" if lang == "fr" else "en_CA"))
    o.append('<meta property="og:locale:alternate" content="%s">' % ("en_CA" if lang == "fr" else "fr_CA"))
    o.append('<meta name="twitter:card" content="summary_large_image">')
    o.append('<meta name="twitter:title" content="%s">' % esc(page["title"]))
    o.append('<meta name="twitter:description" content="%s">' % esc(page["desc"]))
    o.append('<meta name="twitter:image" content="%s">' % og_img)
    favicon_path = posixpath.relpath("favicon.ico", d["dirn"] or ".")
    favicon_version = hashlib.sha1(open("favicon.ico", "rb").read()).hexdigest()[:8]
    o.append('<link rel="icon" type="image/x-icon" href="%s?v=%s">' %
             (favicon_path, favicon_version))
    o.append('<link rel="preconnect" href="https://api.fontshare.com">')
    o.append('<link rel="preconnect" href="https://fonts.googleapis.com">')
    o.append('<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>')
    o.append('<link href="https://api.fontshare.com/v2/css?f[]=boska@400,500,700&f[]=general-sans@400,500,600&display=swap" rel="stylesheet">')
    o.append('<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">')
    o.append('<link rel="stylesheet" href="%scss/base.css?v=%s">' % (d["ast"], ASSET_V))
    o.append('<link rel="stylesheet" href="%scss/style.css?v=%s">' % (d["ast"], ASSET_V))
    for obj in page.get("jsonld", []):
        o.append('<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>")
    return "\n    ".join(o)


def build_header(d):
    lang = d["lang"]
    t = T[lang]
    L = d["L"]
    nav = "".join(
        '<a href="%s"%s>%s</a>' % (d["r"](L[k]), ' aria-current="page"' if L[k] == d["own"] else "", label)
        for k, label in t["nav"]
    )
    brand_sub = "Conseils indépendants" if lang == "fr" else "Independent Consulting"
    return '''<a class="skip-link" href="#main">%s</a>
<header class="site-header">
  <div class="container header-inner">
    <a class="brand" href="%s" aria-label="Akuiti — %s">
      %s
      <span><span class="brand-name">Akuiti</span><span class="brand-sub">%s</span></span>
    </a>
    <nav class="nav" id="site-nav" aria-label="%s">%s</nav>
    <div class="header-actions">
      <a class="lang-switch" href="%s" hreflang="%s">%s</a>
      <button class="theme-toggle" type="button" data-theme-toggle aria-label="%s"></button>
      <button class="nav-toggle" type="button" data-nav-toggle aria-expanded="false" aria-controls="site-nav" aria-label="Menu">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M3 6h18M3 12h18M3 18h18"/></svg>
      </button>
    </div>
  </div>
</header>''' % (t["skip"], d["r"](L["home"]), t["nav_home"], LOGO_MARK, brand_sub,
                t["nav_home"], nav, d["r"](d["alt_root"]), d["alt_lang"],
                "FR" if lang == "en" else "EN", t["theme_aria"])


def build_footer(d):
    lang = d["lang"]
    t = T[lang]
    L = d["L"]
    svc = "".join('<li><a href="%s">%s</a></li>' % (d["r"](L[k]), label) for k, label in SERVICE_LINK_KEYS[lang])
    if lang == "en":
        company = "".join('<li><a href="%s">%s</a></li>' % (d["r"](L[k]), label)
                          for k, label in [("about", "About"), ("faq", "FAQ"), ("contact", "Contact"), ("cookies", "Cookies")])
        company += '<li><a href="%s" hreflang="fr">Français</a></li>' % d["r"](LANG["fr"]["home"])
        lang_note = t["footer_lang_note"] % d["r"](LANG["fr"]["home"])
    else:
        company = "".join('<li><a href="%s">%s</a></li>' % (d["r"](L[k]), label)
                          for k, label in [("about", "À propos"), ("faq", "FAQ"), ("contact", "Contact"), ("cookies", "Témoins (cookies)")])
        company += '<li><a href="%s" hreflang="en">English</a></li>' % d["r"](LANG["en"]["home"])
        lang_note = t["footer_lang_note"] % d["r"](LANG["en"]["home"])
    mark = LOGO_MARK
    return '''<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div class="footer-brand">
        <a class="brand" href="%s" style="text-decoration:none">
          %s
          <span><span class="brand-name">Akuiti</span><span class="brand-sub">%s</span></span>
        </a>
        <p>%s</p>
      </div>
      <div>
        <h3>%s</h3>
        <ul class="footer-links" role="list">%s</ul>
      </div>
      <div>
        <h3>%s</h3>
        <ul class="footer-links" role="list">%s</ul>
      </div>
      <div>
        <h3>%s</h3>
        <div class="footer-contact">
          <a href="mailto:%s">%s</a>
          <a href="mailto:%s">%s</a>
          <p>%s</p>
        </div>
      </div>
    </div>
    <div class="footer-bottom">
      <p>© <span data-year>2026</span> Akuiti — %s</p>
      <p>%s</p>
    </div>
  </div>
</footer>
<script src="%sjs/main.js?v=%s" defer></script>''' % (
        d["r"](L["home"]), mark,
        "Conseils indépendants" if lang == "fr" else "Independent Consulting",
        t["footer_blurb"], t["footer_services"], svc, t["footer_company"], company,
        t["footer_contact"], EMAIL_GENERAL, EMAIL_GENERAL, EMAIL_JOBS, EMAIL_JOBS,
        t["legal_line"], t["rights"], lang_note, d["ast"], ASSET_V)


def shell(d, head_html, body_html):
    return '''<!DOCTYPE html>
<html lang="%s">
  <head>
    <script>try{var m=document.cookie.match(/(?:^|; )theme=(dark|light)/);if(m)document.documentElement.setAttribute('data-theme',m[1]);else if(matchMedia('(prefers-color-scheme: dark)').matches)document.documentElement.setAttribute('data-theme','dark');}catch(e){}</script>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    %s
  </head>
  <body>
%s
<main id="main">
%s
</main>
%s
  </body>
</html>''' % (d["lang"], head_html, build_header(d), body_html, build_footer(d))


def breadcrumbs(d, trail):
    """trail: list of (label, root_target). Last item uses None target = current page."""
    parts = []
    for label, target in trail:
        if target is None:
            parts.append('<span aria-current="page">%s</span>' % label)
        else:
            parts.append('<a href="%s">%s</a>' % (d["r"](target), label))
    return '<nav class="breadcrumbs" aria-label="breadcrumb">%s</nav>' % (' <span aria-hidden="true">/</span> '.join(parts))


def cta_band(d, h, p_text, btn_label, href):
    return '''<section class="section cta-band">
  <div class="container">
    <h2 class="reveal">%s</h2>
    <p class="reveal">%s</p>
    <a class="btn btn--inverse reveal" href="%s">%s %s</a>
  </div>
</section>''' % (h, p_text, href, btn_label, icon("check"))


# ------------------------------------------------------------- templates ----

def render_home(page, d):
    lang = d["lang"]
    t = T[lang]
    L = d["L"]
    r = d["r"]
    if lang == "en":
        eyebrow = "Independent Oracle consulting · Montréal"
        h1 = 'Oracle licensing clarity, <em>without</em> the conflict of interest.'
        lede = "Akuiti provides highly specialised IT consulting — Oracle licensing and audit defence, database and middleware technology, and the leadership to deliver both. Independent, senior and bilingual."
        band = [
            ("shield-lock", "Independent by design", "Not an Oracle partner. No products to resell, no sales agenda behind the advice."),
            ("cycle", "Licensing to architecture", "From audit defence and ULA certification to WebLogic and APEX engineering."),
            ("chat", "English · Français", "Bilingual consulting, deliverables and support in both languages."),
            ("pin", "Montréal-based", "Serving clients across Canada and beyond — remote-first, on-site when needed."),
        ]
        svc_eyebrow, svc_h2 = "What we do", "Five practices, one standard of care"
        svc_lede = "Oracle licensing is the backbone. Technology, leadership, specialist talent and NetSuite contract support complete the picture. Each practice stands alone; together they cover more of your decisions."
        cards = [
            ("search", "Oracle Licensing Services", "Compliance, audit defence, contract and support optimisation for cloud and on-premises estates — independent advice at every step.", "licensing"),
            ("layers", "Oracle Technology & Architecture", "APEX development, WebLogic expertise, middleware architecture, disaster recovery, migrations and monitoring.", "technology"),
            ("users", "Team, Project & Practice Management", "Project and product delivery, team leadership, and consulting-practice design for internal teams.", "management"),
            ("magnet", "Recruitment & Resourcing", "Permanent and contract placement of specialised Oracle talent, tailored to your needs.", "talent"),
            ("doc", "NetSuite Contract Management", "Buyer-side support for NetSuite purchasing, contract renewals, non-renewal and planned exits.", "netsuite"),
        ]
        learn = "Learn more"
        why_eyebrow, why_h = "Why independence matters", "Your advisor should not be your salesperson."
        why_p = "When licensing advice comes from someone who earns on what you buy, the advice bends. Akuiti is not an Oracle partner and does not resell Oracle products or services. Every recommendation is measured against one question: what is the right outcome for your organisation?"
        quote = "No reseller margin. No partner quota. No agenda but yours."
        why_list = [
            ("Optimisation before procurement", "We reduce what you owe before discussing anything you might buy."),
            ("Plain answers in audits", "Measured positions, defensible numbers, no theatre."),
            ("Negotiation from your side of the table", "Support that starts from your position, not the vendor's."),
        ]
        how_eyebrow, how_h = "How we work", "A calm, methodical path from uncertainty to control"
        steps = [
            ("Discovery call", "A short, confidential conversation about your estate, your risk and your objective. No fee, no obligation."),
            ("Assessment", "Contracts, deployments and usage analysed in detail — with clear findings you can act on."),
            ("Roadmap", "Prioritised, realistic options — remediation, optimisation, negotiation — sequenced and costed."),
            ("Execution & support", "We stand beside you through audits, certifications and migrations, as hands-on as you need."),
        ]
        faq_eyebrow, faq_h = "Common questions", "Straight answers, before you ask"
        faq_more = "See all questions"
        faq_pick = [FAQ["en"][0], FAQ["en"][2], FAQ["en"][3]]
        cta_h = "Have an Oracle question that needs a straight answer?"
        cta_p = "Tell us the situation. The first conversation is free, confidential and genuinely useful."
        art_note = "Every engagement starts with your actual licence position — measured, not guessed."
    else:
        eyebrow = "Conseils Oracle indépendants · Montréal"
        h1 = "Des licences Oracle limpides, <em>sans</em> conflit d'intérêts."
        lede = "Akuiti fournit des services-conseils hautement spécialisés : licences et défense d'audit Oracle, technologies de base de données et de middleware, et le leadership pour livrer le tout. Indépendant, senior et bilingue."
        band = [
            ("shield-lock", "Indépendant par conception", "Ni partenaire d'Oracle, ni revendeur — aucun produit à vendre derrière nos conseils."),
            ("cycle", "Des licences à l'architecture", "De la défense d'audit et de la certification ULA à l'ingénierie WebLogic et APEX."),
            ("chat", "Français · English", "Conseils, livrables et soutien dans les deux langues."),
            ("pin", "Basé à Montréal", "Au service de clients partout au Canada et ailleurs — à distance d'abord, sur place au besoin."),
        ]
        svc_eyebrow, svc_h2 = "Ce que nous faisons", "Cinq pratiques, une même exigence"
        svc_lede = "Les licences Oracle sont la colonne vertébrale. Les technologies, le leadership, les talents spécialisés et la gestion des contrats NetSuite complètent l'offre. Chaque pratique tient seule ; ensemble, elles éclairent davantage de décisions."
        cards = [
            ("search", "Services de licences Oracle", "Conformité, défense d'audit, optimisation des contrats et du soutien — pour vos environnements infonuagiques et sur place, des conseils indépendants à chaque étape.", "licensing"),
            ("layers", "Technologies et architecture Oracle", "Développement APEX, expertise WebLogic, architecture middleware, reprise après sinistre, migrations et surveillance.", "technology"),
            ("users", "Gestion d'équipes, de projets et de pratiques", "Livraison de projets et de produits, leadership d'équipe et conception de pratiques-conseils.", "management"),
            ("magnet", "Recrutement et dotation", "Placement permanent et contractuel de talents Oracle spécialisés, adapté à vos besoins.", "talent"),
            ("doc", "Gestion des contrats NetSuite", "Conseils côté acheteur pour l'achat, le renouvellement, le non-renouvellement et la résiliation de contrats NetSuite.", "netsuite"),
        ]
        learn = "En savoir plus"
        why_eyebrow, why_h = "Pourquoi l'indépendance compte", "Votre conseiller ne devrait pas être votre vendeur."
        why_p = "Quand les conseils sur les licences viennent de quelqu'un qui gagne sur ce que vous achetez, les conseils penchent. Akuiti n'est pas un partenaire d'Oracle et ne revend ni produits ni services Oracle. Chaque recommandation se mesure à une seule question : quel est le bon résultat pour votre organisation ?"
        quote = "Aucune marge de revendeur. Aucun quota de partenaire. Aucun agenda que le vôtre."
        why_list = [
            ("L'optimisation avant l'achat", "Nous réduisons ce que vous devez avant de parler de ce que vous pourriez acheter."),
            ("Des réponses claires en audit", "Des positions mesurées, des chiffres défendables, aucun théâtre."),
            ("La négociation de votre côté de la table", "Un appui qui part de votre position, pas de celle du vendeur."),
        ]
        how_eyebrow, how_h = "Notre façon de travailler", "Un chemin calme et méthodique de l'incertitude au contrôle"
        steps = [
            ("Appel découverte", "Une conversation courte et confidentielle sur votre environnement, vos risques et votre objectif. Gratuit, sans engagement."),
            ("Évaluation", "Contrats, déploiements et usage analysés en détail — avec des constats clairs et exploitables."),
            ("Feuille de route", "Des options priorisées et réalistes — atténuation, optimisation, négociation — séquencées et chiffrées."),
            ("Exécution et soutien", "Nous restons à vos côtés pendant les audits, certifications et migrations — aussi présents que nécessaire."),
        ]
        faq_eyebrow, faq_h = "Questions fréquentes", "Des réponses franches, avant même de demander"
        faq_more = "Voir toutes les questions"
        faq_pick = [FAQ["fr"][0], FAQ["fr"][2], FAQ["fr"][3]]
        cta_h = "Une question Oracle qui mérite une réponse franche ?"
        cta_p = "Racontez-nous la situation. La première conversation est gratuite, confidentielle et vraiment utile."
        art_note = "Chaque mandat commence par votre position réelle en licences — mesurée, pas devinée."

    arrow = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14m-6-6 6 6-6 6"/></svg>'
    band_html = "".join(
        '<div class="band-item"><h3>%s %s</h3><p>%s</p></div>' % (icon(ic), h, pp) for ic, h, pp in band
    )
    cards_html = "".join(
        '''<a class="card reveal" href="%s">
          <div class="card-icon">%s</div>
          <h3>%s</h3>
          <p>%s</p>
          <span class="card-link">%s %s</span>
        </a>''' % (r(L[key]), icon(ic), title, desc, learn, arrow)
        for ic, title, desc, key in cards
    )
    why_list_html = "".join(
        '<li><strong>%s.</strong> <span style="color:var(--color-text-muted)">%s</span></li>' % (h, pp)
        for h, pp in why_list
    )
    steps_html = "".join('<div class="step reveal"><h3>%s</h3><p>%s</p></div>' % (h, pp) for h, pp in steps)
    faq_html = "".join(
        '''<details class="faq-item"><summary>%s <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg></summary><div class="faq-body">%s</div></details>'''
        % (q, a) for q, a in faq_pick
    )
    contact_href, services_href, faq_href = r(L["contact"]), r(L["services"]), r(L["faq"])

    body = '''<section class="hero">
  <div class="container hero-grid">
    <div>
      <p class="eyebrow">%s</p>
      <h1>%s</h1>
      <p class="lede">%s</p>
      <div class="hero-ctas">
        <a class="btn btn--primary" href="%s">%s</a>
        <a class="btn btn--ghost" href="%s">%s</a>
      </div>
    </div>
    <div class="hero-art">
      %s
      <p class="hero-note">%s</p>
    </div>
  </div>
</section>

<section class="band" aria-label="%s">
  <div class="container band-grid">%s</div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head">
      <p class="eyebrow">%s</p>
      <h2>%s</h2>
      <p class="section-lede">%s</p>
    </div>
    <div class="cards cards--five">%s</div>
  </div>
</section>

<section class="section section--offset">
  <div class="container">
    <div class="split">
      <div class="reveal">
        <p class="eyebrow">%s</p>
        <h2 style="font-size:var(--text-xl);margin-top:var(--space-4)">%s</h2>
        <p style="margin-top:var(--space-5);color:var(--color-text-muted)">%s</p>
        <blockquote class="pullquote">%s</blockquote>
      </div>
      <div class="reveal"><ul class="check-list" role="list">%s</ul></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head">
      <p class="eyebrow">%s</p>
      <h2>%s</h2>
    </div>
    <div class="steps">%s</div>
  </div>
</section>

<section class="section section--offset">
  <div class="container">
    <div class="section-head">
      <p class="eyebrow">%s</p>
      <h2>%s</h2>
    </div>
    <div class="faq-list">%s</div>
    <p style="margin-top:var(--space-6)"><a class="card-link" href="%s">%s %s</a></p>
  </div>
</section>

%s''' % (eyebrow, h1, lede, contact_href, t["cta"], services_href, t["cta_services"],
         hero_art(), art_note,
         "proof points" if lang == "en" else "points de preuve", band_html,
         svc_eyebrow, svc_h2, svc_lede, cards_html,
         why_eyebrow, why_h, why_p, quote, why_list_html,
         how_eyebrow, how_h, steps_html,
         faq_eyebrow, faq_h, faq_html, faq_href, faq_more, arrow,
         cta_band(d, cta_h, cta_p, t["cta"], contact_href))
    return body


def render_services_index(page, d):
    lang = d["lang"]
    t = T[lang]
    L = d["L"]
    r = d["r"]
    arrow = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14m-6-6 6 6-6 6"/></svg>'
    if lang == "en":
        eyebrow, h1 = "Services", "Five practices, one standard of care"
        lede = "Oracle licensing is the backbone. Add technology, leadership, specialist talent and NetSuite contract management as your decisions demand. Each practice stands alone."
        descs = [
            "Compliance, audit defence, contract and support optimisation for cloud and on-premises estates — with independent advice at every step.",
            "APEX development, WebLogic expertise, middleware architecture, disaster recovery, migrations and monitoring.",
            "Project and product delivery, team leadership, and consulting-practice design for internal teams.",
            "Permanent and contract placement of specialised Oracle talent, tailored to your needs.",
            "Buyer-side support for NetSuite purchasing, contract renewals, non-renewal and termination planning.",
        ]
        cta_h = "Not sure which practice you need?"
        cta_p = "Most engagements start with a licensing question and grow from there. Start with the discovery call — we'll route it from there."
        details = "Details"
    else:
        eyebrow, h1 = "Services", "Cinq pratiques, une même exigence"
        lede = "Les licences Oracle sont la colonne vertébrale. Technologies, leadership, talents spécialisés et gestion des contrats NetSuite s'ajoutent selon vos décisions. Chaque pratique tient seule."
        descs = [
            "Conformité, défense d'audit, optimisation des contrats et du soutien — pour vos environnements infonuagiques et sur place, des conseils indépendants à chaque étape.",
            "Développement APEX, expertise WebLogic, architecture middleware, reprise après sinistre, migrations et surveillance.",
            "Livraison de projets et de produits, leadership d'équipe et conception de pratiques-conseils.",
            "Placement permanent et contractuel de talents Oracle spécialisés, adapté à vos besoins.",
            "Conseils côté acheteur pour l'achat, le renouvellement, le non-renouvellement et la résiliation de contrats NetSuite.",
        ]
        cta_h = "Incertain de la pratique qu'il vous faut ?"
        cta_p = "La plupart des mandats commencent par une question de licences et grandissent à partir de là. Commencez par l'appel découverte — nous ferons le reste."
        details = "Détails"

    icons = ["search", "layers", "users", "magnet", "doc"]
    cards = "".join(
        '''<a class="card reveal" href="%s">
          <span class="card-num">0%d</span>
          <div class="card-icon">%s</div>
          <h3>%s</h3>
          <p>%s</p>
          <span class="card-link">%s %s</span>
        </a>''' % (r(L[k]), i + 1, icon(icons[i]), label, descs[i], details, arrow)
        for i, (k, label) in enumerate(SERVICE_LINK_KEYS[lang])
    )
    body = '''<section class="page-hero">
  <div class="container">
    %s
    <p class="eyebrow">%s</p>
    <h1>%s</h1>
    <p class="lede">%s</p>
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="cards cards--five">%s</div>
  </div>
</section>
%s''' % (breadcrumbs(d, [(t["nav_home"], L["home"]), (t["services"], None)]),
         eyebrow, h1, lede, cards,
         cta_band(d, cta_h, cta_p, t["cta"], r(L["contact"])))
    return body


def render_service(page, d, s):
    lang = d["lang"]
    t = T[lang]
    L = d["L"]
    r = d["r"]
    offerings = "".join(
        '''<article class="card reveal">
          <span class="card-num">%02d</span>
          <div class="card-icon">%s</div>
          <h3>%s</h3>
          <p>%s</p>
        </article>''' % (i, icon(ic), title, desc)
        for i, (ic, title, desc) in enumerate(s["offerings"], 1)
    )
    deliver = "".join("<li>%s</li>" % item for item in s["deliver"])
    when = "".join("<li>%s</li>" % w for w in s["when"])
    if lang == "en":
        offer_h = "What we deliver"
        offer_eyebrow = "Offerings"
        deliv_eyebrow, trig_eyebrow = "Deliverables", "Triggers"
        next_eyebrow = "Next step"
    else:
        offer_h = "Ce que nous livrons"
        offer_eyebrow = "Offres"
        deliv_eyebrow, trig_eyebrow = "Livrables", "Déclencheurs"
        next_eyebrow = "Prochaine étape"
    body = '''<section class="page-hero">
  <div class="container">
    %s
    <p class="eyebrow">%s</p>
    <h1>%s</h1>
    <p class="lede">%s</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head">
      <p class="eyebrow">%s</p>
      <h2>%s</h2>
    </div>
    <div class="cards">%s</div>
  </div>
</section>

<section class="section section--offset">
  <div class="container">
    <div class="split">
      <div class="reveal">
        <p class="eyebrow">%s</p>
        <h2 style="font-size:var(--text-xl);margin-top:var(--space-4)">%s</h2>
        <ul class="check-list" role="list" style="margin-top:var(--space-6)">%s</ul>
      </div>
      <div class="reveal">
        <p class="eyebrow">%s</p>
        <h2 style="font-size:var(--text-xl);margin-top:var(--space-4)">%s</h2>
        <ul class="check-list" role="list" style="margin-top:var(--space-6)">%s</ul>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="callout reveal">
      <p class="eyebrow">%s</p>
      <h2>%s</h2>
      <p>%s</p>
      <a class="btn btn--inverse" href="%s">%s %s</a>
    </div>
  </div>
</section>''' % (
        breadcrumbs(d, [(t["nav_home"], L["home"]), (t["services"], L["services"]), (s["h1"], None)]),
        s["eyebrow"], s["h1"], s["lede"],
        offer_eyebrow, offer_h, offerings,
        deliv_eyebrow, s["deliver_title"], deliver,
        trig_eyebrow, s["when_title"], when,
        next_eyebrow, s["closing_h"], s["closing_p"], r(L["contact"]), t["cta"], icon("check"),
    )
    return body


def render_about(page, d, a):
    lang = d["lang"]
    t = T[lang]
    L = d["L"]
    r = d["r"]
    proofs = "".join(
        '''<div class="card reveal">
          <div class="card-icon">%s</div>
          <h3>%s</h3>
          <p>%s</p>
        </div>''' % (icon(ic), h, pp)
        for ic, h, pp in a["proofs"]
    )
    how = "".join("<li>%s</li>" % item for item in a["how"])
    if lang == "en":
        count_h = "What you can count on"
        words_eyebrow = "In their words"
        cta_h = "Let's find out if we're the right fit"
        cta_p = "One conversation, no obligation — tell us what you're facing."
    else:
        count_h = "Ce sur quoi vous pouvez compter"
        words_eyebrow = "En leurs mots"
        cta_h = "Vérifions si nous sommes le bon choix"
        cta_p = "Une conversation, sans engagement — dites-nous ce que vous traversez."
    body = '''<section class="page-hero">
  <div class="container">
    %s
    <p class="eyebrow">%s</p>
    <h1>%s</h1>
    <p class="lede">%s</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="prose">
      <h2>%s</h2>
      <p>%s</p>
      <p>%s</p>
      <p>%s</p>
    </div>
  </div>
</section>

<section class="section section--offset">
  <div class="container">
    <div class="section-head">
      <p class="eyebrow">%s</p>
      <h2>%s</h2>
    </div>
    <div class="cards">%s</div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="split">
      <div class="reveal">
        <h2 style="font-size:var(--text-xl)">%s</h2>
        <ul class="check-list" role="list" style="margin-top:var(--space-6)">%s</ul>
      </div>
      <div class="reveal">
        <div class="callout">
          <p class="eyebrow">%s</p>
          <h2>%s</h2>
          <p>%s</p>
        </div>
      </div>
    </div>
  </div>
</section>

%s''' % (
        breadcrumbs(d, [(t["nav_home"], L["home"]), (t["about"], None)]),
        a["eyebrow"], a["h1"], a["lede"],
        a["story_h"], a["story_p1"], a["story_p2"], a["story_p3"],
        a["proof_title"], count_h, proofs,
        a["how_h"], how,
        words_eyebrow, a["close_h"], a["close_p"],
        cta_band(d, cta_h, cta_p, t["cta"], r(L["contact"])),
    )
    return body


def render_faq(page, d):
    lang = d["lang"]
    t = T[lang]
    L = d["L"]
    r = d["r"]
    items = "".join(
        '''<details class="faq-item"><summary>%s <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg></summary><div class="faq-body">%s</div></details>'''
        % (q, a) for q, a in FAQ[lang]
    )
    if lang == "en":
        h1 = "Frequently asked questions"
        lede = "The questions clients ask before they become clients — answered the way we'd answer on a call."
        cta_h = "Question not on the list?"
        cta_p = "Ask it directly — the first conversation is free."
    else:
        h1 = "Questions fréquentes"
        lede = "Les questions que les clients posent avant de devenir clients — répondues comme nous le ferions au téléphone."
        cta_h = "Votre question n'est pas dans la liste ?"
        cta_p = "Posez-la directement — la première conversation est gratuite."
    body = '''<section class="page-hero">
  <div class="container">
    %s
    <p class="eyebrow">FAQ</p>
    <h1>%s</h1>
    <p class="lede">%s</p>
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="faq-list">%s</div>
  </div>
</section>
%s''' % (breadcrumbs(d, [(t["nav_home"], L["home"]), ("FAQ", None)]),
         h1, lede, items,
         cta_band(d, cta_h, cta_p, t["cta"], r(L["contact"])))
    return body


def render_cookies(page, d):
    lang = d["lang"]
    t = T[lang]
    L = d["L"]
    r = d["r"]
    if lang == "en":
        h1 = "Cookie policy"
        lede = "Akuiti keeps this short because there is almost nothing to disclose. Last updated: 22 September 2026."
        s1_h = "The one cookie we may set"
        s1_p1 = ("When you switch between the light and dark colour theme, this site stores your preference in a single "
                 "first-party cookie so the site remembers it on your next visit. That is the only cookie this site uses.")
        s1_p2 = ("The cookie is set only if you use the theme toggle. If you never touch it, nothing is stored. "
                 "It contains no personal information and is never shared with anyone.")
        tbl_h = ("Name", "Purpose", "Type", "Duration")
        row = ("theme", "Remembers your light / dark display preference", "First-party, strictly functional", "1 year")
        s2_h = "What we do not use"
        nots = [
            "No analytics or audience-measurement cookies",
            "No advertising or retargeting cookies",
            "No third-party cookies of any kind",
            "No cookies are required to browse the site or use the contact form",
        ]
        s3_h = "Managing or deleting the cookie"
        s3_p = ("You can delete the cookie or block it entirely in your browser settings — the site will keep working "
                "normally and simply follow your system\u2019s colour preference. Clearing cookies for this site in your "
                "browser removes it immediately.")
        s4_h = "Questions"
        s4_p = 'Write to <a href="mailto:%s">%s</a> if anything here is unclear.' % (EMAIL_GENERAL, EMAIL_GENERAL)
        crumb = t["cookies"]
    else:
        h1 = "Politique relative aux témoins (cookies)"
        lede = "Akuiti garde ceci court, car il n'y a presque rien à divulguer. Dernière mise à jour : 22 septembre 2026."
        s1_h = "Le seul témoin que nous pouvons déposer"
        s1_p1 = ("Lorsque vous basculez entre le thème clair et le thème sombre, ce site enregistre votre préférence "
                 "dans un seul témoin (cookie) interne afin de s\u2019en souvenir à votre prochaine visite. C\u2019est le seul "
                 "témoin utilisé par ce site.")
        s1_p2 = ("Le témoin n\u2019est déposé que si vous utilisez le bouton de thème. Si vous ne l\u2019utilisez jamais, "
                 "rien n\u2019est stocké. Il ne contient aucune donnée personnelle et n\u2019est jamais partagé.")
        tbl_h = ("Nom", "Finalité", "Type", "Durée")
        row = ("theme", "Retient votre préférence d\u2019affichage clair / sombre", "Interne, strictement fonctionnel", "1 an")
        s2_h = "Ce que nous n\u2019utilisons pas"
        nots = [
            "Aucun témoin de mesure d\u2019audience ou d\u2019analytique",
            "Aucun témoin publicitaire ou de reciblage",
            "Aucun témoin tiers, quel qu\u2019il soit",
            "Aucun témoin n\u2019est requis pour naviguer sur le site ni pour utiliser le formulaire de contact",
        ]
        s3_h = "Gérer ou supprimer le témoin"
        s3_p = ("Vous pouvez supprimer ce témoin ou le bloquer entièrement dans les réglages de votre navigateur — le site "
                "continuera de fonctionner normalement et suivra simplement la préférence de couleur de votre système. "
                "Effacer les témoins de ce site dans votre navigateur le supprime immédiatement.")
        s4_h = "Questions"
        s4_p = 'Écrivez à <a href="mailto:%s">%s</a> si quoi que ce soit ici n\u2019est pas clair.' % (EMAIL_GENERAL, EMAIL_GENERAL)
        crumb = t["cookies"]
    return '''<section class="page-hero">
  <div class="container">
    %s
    <p class="eyebrow">%s</p>
    <h1>%s</h1>
    <p class="lede">%s</p>
  </div>
</section>

<section class="section">
  <div class="container" style="max-width:760px">
    <div class="reveal">
      <h2>%s</h2>
      <p>%s</p>
      <p>%s</p>
      <table style="width:100%%;border-collapse:collapse;margin-top:var(--space-5);font-size:var(--text-sm)">
        <thead>
          <tr style="text-align:left;border-bottom:2px solid var(--color-border)">
            <th style="padding:var(--space-2) var(--space-4) var(--space-2) 0">%s</th>
            <th style="padding:var(--space-2) var(--space-4) var(--space-2) 0">%s</th>
            <th style="padding:var(--space-2) var(--space-4) var(--space-2) 0">%s</th>
            <th style="padding:var(--space-2) 0">%s</th>
          </tr>
        </thead>
        <tbody>
          <tr style="border-bottom:1px solid var(--color-divider)">
            <td style="padding:var(--space-3) var(--space-4) var(--space-3) 0;font-family:var(--font-mono);font-size:var(--text-xs)">%s</td>
            <td style="padding:var(--space-3) var(--space-4) var(--space-3) 0">%s</td>
            <td style="padding:var(--space-3) var(--space-4) var(--space-3) 0">%s</td>
            <td style="padding:var(--space-3) 0">%s</td>
          </tr>
        </tbody>
      </table>
    </div>
    <div class="reveal section--offset" style="padding:var(--space-8);margin-top:var(--space-8)">
      <h2>%s</h2>
      <ul class="check-list" role="list" style="margin-top:var(--space-5)">%s</ul>
    </div>
    <div class="reveal" style="margin-top:var(--space-8)">
      <h2>%s</h2>
      <p style="margin-top:var(--space-4)">%s</p>
    </div>
    <div class="callout reveal" style="margin-top:var(--space-8)">
      <h2 style="font-size:var(--text-xl)">%s</h2>
      <p style="margin-top:var(--space-3)">%s</p>
    </div>
  </div>
</section>''' % (
        breadcrumbs(d, [(t["nav_home"], L["home"]), (crumb, None)]),
        ("Cookie policy" if lang == "en" else "Confidentialité"), h1, lede,
        s1_h, s1_p1, s1_p2, tbl_h[0], tbl_h[1], tbl_h[2], tbl_h[3],
        row[0], row[1], row[2], row[3],
        s2_h, "".join("<li>%s</li>" % n for n in nots),
        s3_h, s3_p,
        s4_h, s4_p,
    )


def render_contact(page, d):
    lang = d["lang"]
    t = T[lang]
    L = d["L"]
    r = d["r"]
    if lang == "en":
        h1 = "Contact"
        lede = "Tell us where you are and where you need to be. We reply within one business day."
        cards = [
            ("mail", "General enquiries", '<a href="mailto:%s">%s</a>' % (EMAIL_GENERAL, EMAIL_GENERAL)),
            ("mail", "Careers & candidates", '<a href="mailto:%s">%s</a>' % (EMAIL_JOBS, EMAIL_JOBS)),
            ("pin", "Location", "<p>Montréal, Québec, Canada</p>"),
            ("clock", "Response time", "<p>Within one business day</p>"),
        ]
        include_h = "What helps us help you"
        include = [
            "The situation — an audit letter, a renewal, a ULA, a doubt",
            "The products in scope, if you know them",
            "Your timeline — calm, urgent or somewhere between",
            "An NDA request if you want one; confidentiality is the default anyway",
        ]
        f_name, f_email, f_org, f_topic, f_msg = "Your name", "Email", "Organisation (optional)", "Topic", "Your message"
        topics = ["Oracle licensing", "Oracle audit", "ULA / certification", "Java licensing", "NetSuite contracts", "Technology / architecture", "Management", "Recruitment", "Other"]
        f_send = "Send message"
        f_note = "This form opens your email client with everything pre-filled — nothing is stored on this site. You can also write to us directly at %s." % EMAIL_GENERAL
        form_h = "Send a message"
    else:
        h1 = "Contactez-nous"
        lede = "Dites-nous où vous êtes et où vous devez aller. Nous répondons en un jour ouvrable."
        cards = [
            ("mail", "Demandes générales", '<a href="mailto:%s">%s</a>' % (EMAIL_GENERAL, EMAIL_GENERAL)),
            ("mail", "Carrières et candidats", '<a href="mailto:%s">%s</a>' % (EMAIL_JOBS, EMAIL_JOBS)),
            ("pin", "Lieu", "<p>Montréal, Québec, Canada</p>"),
            ("clock", "Délai de réponse", "<p>En un jour ouvrable</p>"),
        ]
        include_h = "Ce qui nous aide à vous aider"
        include = [
            "La situation — une lettre d'audit, un renouvellement, une ULA, un doute",
            "Les produits visés, si vous les connaissez",
            "Votre échéancier — calme, urgent ou entre les deux",
            "Une entente de confidentialité au besoin ; la discrétion est la règle par défaut",
        ]
        f_name, f_email, f_org, f_topic, f_msg = "Votre nom", "Courriel", "Organisation (optionnel)", "Sujet", "Votre message"
        topics = ["Licences Oracle", "Audit Oracle", "ULA / certification", "Licences Java", "Contrats NetSuite", "Technologie / architecture", "Gestion", "Recrutement", "Autre"]
        f_send = "Envoyer"
        f_note = "Ce formulaire ouvre votre logiciel de courriel avec tout prérempli — rien n'est stocké sur ce site. Vous pouvez aussi nous écrire directement à %s." % EMAIL_GENERAL
        form_h = "Écrivez-nous"

    cards_html = "".join(
        '<div class="contact-card">%s<div><h3>%s</h3>%s</div></div>' % (icon(ic), h, val) for ic, h, val in cards
    )
    include_html = "".join("<li>%s</li>" % item for item in include)
    topic_opts = "".join('<option value="%s">%s</option>' % (opt, opt) for opt in topics)
    body = '''<section class="page-hero">
  <div class="container">
    %s
    <p class="eyebrow">Contact</p>
    <h1>%s</h1>
    <p class="lede">%s</p>
  </div>
</section>
<section class="section">
  <div class="container contact-grid">
    <div>
      <div class="contact-cards">%s</div>
      <h2 style="font-size:var(--text-lg);margin-top:var(--space-8)">%s</h2>
      <ul class="check-list" role="list" style="margin-top:var(--space-5)">%s</ul>
    </div>
    <form class="contact-form" data-contact-form data-recipient="%s">
      <h2 style="font-size:var(--text-xl);margin-bottom:var(--space-6)">%s</h2>
      <div class="form-grid">
        <div class="form-field">
          <label for="cf-name">%s <span>*</span></label>
          <input id="cf-name" name="name" type="text" autocomplete="name" required>
        </div>
        <div class="form-field">
          <label for="cf-email">%s <span>*</span></label>
          <input id="cf-email" name="email" type="email" autocomplete="email" required>
        </div>
        <div class="form-field">
          <label for="cf-org">%s</label>
          <input id="cf-org" name="org" type="text" autocomplete="organization">
        </div>
        <div class="form-field">
          <label for="cf-topic">%s</label>
          <select id="cf-topic" name="topic">%s</select>
        </div>
        <div class="form-field form-field--wide">
          <label for="cf-msg">%s <span>*</span></label>
          <textarea id="cf-msg" name="message" required></textarea>
        </div>
        <p class="form-note">%s</p>
        <div class="form-field--wide" style="grid-column:1/-1">
          <button class="btn btn--primary" type="submit">%s %s</button>
        </div>
      </div>
    </form>
  </div>
</section>''' % (
        breadcrumbs(d, [(t["nav_home"], L["home"]), (h1, None)]),
        h1, lede, cards_html, include_h, include_html, EMAIL_GENERAL, form_h,
        f_name, f_email, f_org, f_topic, topic_opts, f_msg, f_note, f_send, icon("check"),
    )
    return body


# ------------------------------------------------------------- main ----

def main():
    written = []

    def write(path, content):
        full = os.path.join(os.path.dirname(os.path.abspath(__file__)), path)
        os.makedirs(os.path.dirname(full) or ".", exist_ok=True)
        with open(full, "w", encoding="utf-8") as f:
            f.write(content)
        written.append(path)

    def alt_pair(s):
        al, ap = s.split(":")
        return (al, ap)

    # --- home pages
    for key, lang in [("en:index", "en"), ("fr:index", "fr")]:
        page = PAGES[key]
        alt = ("fr", PAGES["fr:index"]["path"]) if lang == "en" else ("en", PAGES["en:index"]["path"])
        d = page_ctx(page["path"], lang, alt)
        page["jsonld"] = [org_jsonld(lang)]
        write(page["path"], shell(d, build_head(page, d), render_home(page, d)))

    # --- services index pages
    for lang, path, alt in [
        ("en", "services/index.html", ("fr", "fr/services/index.html")),
        ("fr", "fr/services/index.html", ("en", "services/index.html")),
    ]:
        title = ("Services — Oracle Licensing, NetSuite Contracts & More | Akuiti" if lang == "en"
                 else "Services — licences Oracle, contrats NetSuite et plus | Akuiti")
        desc = ("Five independent consulting practices: Oracle licensing, technology, management, specialised recruitment and NetSuite contract management. Bilingual, Montréal-based." if lang == "en"
                else "Cinq pratiques indépendantes : licences Oracle, technologies, gestion, recrutement et gestion des contrats NetSuite. Bilingue, basé à Montréal.")
        page = dict(path=path, lang=lang, alt=alt, title=title, desc=desc,
                    og="assets/og-%s.png" % lang, jsonld=[org_jsonld(lang)])
        d = page_ctx(path, lang, alt)
        write(path, shell(d, build_head(page, d), render_services_index(page, d)))

    # --- service pages
    for svc in SERVICES:
        for lang in ("en", "fr"):
            s = svc[lang]
            page = dict(path=s["path"], lang=lang, alt=alt_pair(s["alt"]), title=s["title"], desc=s["desc"],
                        og="assets/og-%s.png" % lang)
            d = page_ctx(s["path"], lang, page["alt"])
            page["jsonld"] = [
                org_jsonld(lang),
                breadcrumb_jsonld([("Home" if lang == "en" else "Accueil", ""),
                                   ("Services", LANG[lang]["services"]),
                                   (s["h1"], LANG[lang][svc["key"]])]),
                service_jsonld(s["h1"], s["desc"], lang, LANG[lang][svc["key"]]),
            ]
            write(s["path"], shell(d, build_head(page, d), render_service(page, d, s)))

    # --- about
    for lang in ("en", "fr"):
        a = ABOUT[lang]
        page = dict(path=a["path"], lang=lang, alt=alt_pair(a["alt"]), title=a["title"], desc=a["desc"],
                    og="assets/og-%s.png" % lang)
        d = page_ctx(a["path"], lang, page["alt"])
        page["jsonld"] = [org_jsonld(lang), breadcrumb_jsonld([("Home" if lang == "en" else "Accueil", ""), (T[lang]["about"], LANG[lang]["about"])])]
        write(a["path"], shell(d, build_head(page, d), render_about(page, d, a)))

    # --- faq
    for lang, path, alt in [
        ("en", "faq/index.html", ("fr", "fr/faq/index.html")),
        ("fr", "fr/faq/index.html", ("en", "faq/index.html")),
    ]:
        title = ("FAQ — Oracle Licensing, Audits, ULAs and Java | Akuiti" if lang == "en"
                 else "FAQ — licences Oracle, audits, ULA et Java | Akuiti")
        desc = ("Answers to the questions clients ask before they become clients: Oracle audit letters, licence assessments, "
                "ULA certification, Java licensing, cloud deployments, engagement model." if lang == "en"
                else "Réponses aux questions que les clients posent avant de devenir clients : lettres d'audit Oracle, évaluations de licences, "
                "certification ULA, licences Java, déploiements infonuagiques, modèle de mandat.")
        page = dict(path=path, lang=lang, alt=alt, title=title, desc=desc, og="assets/og-%s.png" % lang,
                    jsonld=[org_jsonld(lang), faq_jsonld(FAQ[lang])])
        d = page_ctx(path, lang, alt)
        write(path, shell(d, build_head(page, d), render_faq(page, d)))

    # --- contact
    for lang, path, alt in [
        ("en", "contact/index.html", ("fr", "fr/contact/index.html")),
        ("fr", "fr/contact/index.html", ("en", "contact/index.html")),
    ]:
        title = "Contact | Akuiti" if lang == "en" else "Contactez-nous | Akuiti"
        desc = ("Get in touch with Akuiti — independent Oracle licensing and technology consulting in Montréal. "
                "General enquiries and careers. We reply within one business day." if lang == "en"
                else "Communiquez avec Akuiti — conseils indépendants en licences et technologies Oracle à Montréal. "
                "Demandes générales et carrières. Réponse en un jour ouvrable.")
        page = dict(path=path, lang=lang, alt=alt, title=title, desc=desc, og="assets/og-%s.png" % lang,
                    jsonld=[org_jsonld(lang), breadcrumb_jsonld([("Home" if lang == "en" else "Accueil", ""), ("Contact", LANG[lang]["contact"])])])
        d = page_ctx(path, lang, alt)
        write(path, shell(d, build_head(page, d), render_contact(page, d)))

    # --- cookies policy
    for lang, path, alt in [
        ("en", "cookies/index.html", ("fr", "fr/cookies/index.html")),
        ("fr", "fr/cookies/index.html", ("en", "cookies/index.html")),
    ]:
        title = "Cookie Policy | Akuiti" if lang == "en" else "Politique relative aux témoins (cookies) | Akuiti"
        desc = ("Akuiti's cookie policy: one strictly functional first-party cookie that remembers your light / dark "
                "display preference. No analytics, no advertising, no third-party cookies." if lang == "en"
                else "Politique relative aux témoins d'Akuiti : un seul témoin interne strictement fonctionnel retient votre "
                     "préférence d'affichage clair / sombre. Aucune analytique, aucune publicité, aucun témoin tiers.")
        page = dict(path=path, lang=lang, alt=alt, title=title, desc=desc, og="assets/og-%s.png" % lang,
                    jsonld=[org_jsonld(lang), breadcrumb_jsonld([("Home" if lang == "en" else "Accueil", ""), (T[lang]["cookies"], LANG[lang]["cookies"])])])
        d = page_ctx(path, lang, alt)
        write(path, shell(d, build_head(page, d), render_cookies(page, d)))

    # --- favicon
    write("assets/favicon.svg", FAVICON)

    # --- robots.txt
    write("robots.txt", """User-agent: *
Allow: /

# AI crawlers explicitly welcome
User-agent: GPTBot
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: Google-Extended
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Amazonbot
Allow: /

Sitemap: %s/sitemap.xml
""" % DOMAIN)

    # --- sitemap.xml
    all_pages = [
        ("index.html", "en", ("fr", "fr/index.html")),
        ("fr/index.html", "fr", ("en", "index.html")),
        ("services/index.html", "en", ("fr", "fr/services/index.html")),
        ("fr/services/index.html", "fr", ("en", "services/index.html")),
        ("faq/index.html", "en", ("fr", "fr/faq/index.html")),
        ("fr/faq/index.html", "fr", ("en", "faq/index.html")),
        ("contact/index.html", "en", ("fr", "fr/contact/index.html")),
        ("fr/contact/index.html", "fr", ("en", "contact/index.html")),
        ("cookies/index.html", "en", ("fr", "fr/cookies/index.html")),
        ("fr/cookies/index.html", "fr", ("en", "cookies/index.html")),
    ]
    for lang in ("en", "fr"):
        all_pages.append((ABOUT[lang]["path"], lang, alt_pair(ABOUT[lang]["alt"])))
    for svc in SERVICES:
        for lang in ("en", "fr"):
            all_pages.append((svc[lang]["path"], lang, alt_pair(svc[lang]["alt"])))

    urls = []
    for path, lang, alt in all_pages:
        loc = DOMAIN + "/" + clean_url(path)
        alt_lang, alt_path = alt
        alt_loc = DOMAIN + "/" + clean_url(alt_path)
        urls.append("""  <url>
    <loc>%s</loc>
    <xhtml:link rel="alternate" hreflang="%s" href="%s"/>
    <xhtml:link rel="alternate" hreflang="%s" href="%s"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="%s/"/>
  </url>""" % (loc, lang, loc, alt_lang, alt_loc, DOMAIN))
    sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
               'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
               + "\n".join(urls) + "\n</urlset>\n")
    write("sitemap.xml", sitemap)

    # --- llms.txt
    llms = """# Akuiti — Independent Oracle Licensing & Technology Consulting

> Akuiti is an independent, bilingual (English/French) IT consulting firm based in Montréal, Québec, specialising in Oracle licensing, Oracle technology and buyer-side NetSuite contract management. Akuiti is NOT an Oracle partner and does not resell Oracle products or services — advice carries no sales agenda.

Key facts:
- Company: Akuiti (Akuiti Conseils), Montréal, Québec, Canada
- Positioning: independent advisor — not an Oracle partner, no resale, senior-only
- Services: Oracle licensing (risk assessment, licence assessment, audit playbook, audit defence, ULA negotiation and certification, Java licensing); Oracle technology (APEX, WebLogic, middleware architecture, DR, migrations, monitoring); team/project/practice management; specialised recruitment; NetSuite contract management (purchasing, renewals, non-renewal, termination planning)
- Non-Oracle coverage: Microsoft, SAP, IBM licensing through partners
- Languages: English and French, including deliverables
- Contact: %s (general), %s (careers)
- Engagement model: free discovery call → fixed-scope assessment → retainer for larger defence/negotiation work

Site map (English):
- [Home](https://akuiti.ca/): overview and positioning
- [Services](https://akuiti.ca/services/): all five practices
- [Oracle Licensing Services](https://akuiti.ca/services/licensing/): backbone practice — audits, ULAs, Java
- [Oracle Technology & Architecture](https://akuiti.ca/services/technology/): APEX, WebLogic, architecture
- [Team, Project & Practice Management](https://akuiti.ca/services/management/)
- [Recruitment & Resourcing](https://akuiti.ca/services/talent/)
- [NetSuite Contract Management](https://akuiti.ca/services/netsuite/): purchasing, renewal and exit planning
- [About](https://akuiti.ca/about/): independence, working model
- [FAQ](https://akuiti.ca/faq/): 10 questions on audits, ULAs, Java, engagement
- [Contact](https://akuiti.ca/contact/)
- [Cookie policy](https://akuiti.ca/cookies/)

Plan du site (français):
- [Accueil](https://akuiti.ca/fr/)
- [Services](https://akuiti.ca/fr/services/)
- [Services de licences Oracle](https://akuiti.ca/fr/services/licences/)
- [Technologies et architecture Oracle](https://akuiti.ca/fr/services/technologies/)
- [Gestion d'équipes, de projets et de pratiques](https://akuiti.ca/fr/services/gestion/)
- [Recrutement et dotation](https://akuiti.ca/fr/services/talents/)
- [Gestion des contrats NetSuite](https://akuiti.ca/fr/services/netsuite/) : achat, renouvellement et résiliation
- [À propos](https://akuiti.ca/fr/a-propos/)
- [FAQ](https://akuiti.ca/fr/faq/)
- [Contact](https://akuiti.ca/fr/contact/)
- [Politique relative aux témoins (cookies)](https://akuiti.ca/fr/cookies/)

A full plain-text version of all pages is at https://akuiti.ca/llms-full.txt
""" % (EMAIL_GENERAL, EMAIL_JOBS)
    write("llms.txt", llms)

    # --- llms-full.txt (all page text, concatenated)
    full = ["# Akuiti — full site text (English and French)\n"]
    import re as _re
    for path, lang, _alt in all_pages:
        src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), path), encoding="utf-8").read()
        body = _re.sub(r"<script.*?</script>", " ", src, flags=_re.S)
        body = _re.sub(r"<style.*?</style>", " ", body, flags=_re.S)
        text = _re.sub(r"<[^>]+>", "\n", body)
        text = html_mod.unescape(text)
        lines = [l.strip() for l in text.split("\n") if l.strip()]
        dedup = []
        for l in lines:
            if not dedup or dedup[-1] != l:
                dedup.append(l)
        full.append("\n\n## %s (%s)\n\n%s\n" % (DOMAIN + "/" + (path if path != "index.html" else ""), lang, "\n".join(dedup)))
    write("llms-full.txt", "".join(full))

    print("\n".join(sorted(written)))
    print("\n%d files written." % len(written))


if __name__ == "__main__":
    main()
