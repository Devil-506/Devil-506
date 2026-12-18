# Habib Lahmar — Génie biomédical | Biomedical Engineering

**Élève ingénieur en dernière année · Technologies innovantes de santé (TIS) · ISTMT, Tunis**

Je développe des prototypes de recherche et d'ingénierie à l'intersection du traitement du signal physiologique, de l'imagerie médicale, de l'instrumentation connectée et de l'intelligence artificielle. Mon objectif en Master est d'approfondir la conception et l'évaluation rigoureuse de systèmes biomédicaux intelligents.

[**Portfolio interactif en français**](https://habib-projects-portfolio.vercel.app) · [**Projets et code source**](https://github.com/Devil-506?tab=repositories) · [**Vérification des déploiements**](https://github.com/Devil-506/Devil-506/actions/workflows/production-smoke.yml)

## Projets principaux — à découvrir en priorité

### 01 · SafeWatch — Signaux physiologiques et IoT
Architecture ESP32 / IMU, acquisition de mesures, React, API Express, Supabase et service d'inférence temporelle. L'expérience autonome montre comment une interruption de 300 ms à 50 Hz peut masquer un pic malgré 97 % de couverture.

[Code et architecture](https://github.com/Devil-506/safewatch) · [Expérience interactive sans compte](https://habib-projects-portfolio.vercel.app/labs/mouvement.html) · [Application](https://safewatch-kcma.vercel.app) · [Tests](https://github.com/Devil-506/safewatch/actions)

**Benchmark sur signaux inertiels réels :** 84,52 % de balanced accuracy sur 2 947 fenêtres de neuf participants indépendants (UCI HAR, six activités quotidiennes). [Protocole et résultats](https://github.com/Devil-506/safewatch/tree/main/research) · [Exécution CI](https://github.com/Devil-506/safewatch/actions/runs/50263060930). Ce benchmark ne valide ni les chutes ni les crises Alzheimer.

*Limite : l'inférence du modèle fourni est bloquée tant que la transformation d'entraînement à 48 caractéristiques n'est pas restaurée.*

### 02 · DocAssist — Intelligence documentaire locale
Système React/TypeScript et FastAPI avec Ollama, ChromaDB, OCR, recherche documentaire, attribution des sources et contrôle des requêtes SQL. Code complet, configuration Docker et tests disponibles.

[Code complet](https://github.com/Devil-506/DocAssist) · [Laboratoire public sans compte](https://habib-docassist-lab.vercel.app) · [Résultats CI](https://github.com/Devil-506/DocAssist/actions/runs/50264664643)

**259 tests frontend/backend réussis**, un test ignoré, et 6 tests supplémentaires pour le laboratoire public. La démonstration utilise une recherche lexicale locale, distincte du système RAG complet.

### 03 · DICOM — Imagerie et traitement numérique
Fenêtrage CT, conversion en unités Hounsfield, analyse des régions d'intérêt et étude d'un classifieur de radiographies. Le laboratoire de seuils exploite les résultats de 624 images de test.

[Code et protocole](https://github.com/Devil-506/DICOM) · [Fenêtrage interactif](https://dicom-ten.vercel.app/scanner.html) · [Analyse des seuils](https://dicom-ten.vercel.app/seuil.html) · [Tests](https://github.com/Devil-506/DICOM/actions)

### 04 · E-Nose Digital Twin — Instrumentation et ML
Chambre multicapteur simulée, firmware ESP32, extraction de caractéristiques, classification et validation groupée par sujet synthétique. Balanced accuracy de 95,8 % sur 48 essais simulés de sujets distincts du groupe d'entraînement.

[Code et protocole](https://github.com/Devil-506/Enose-Digital-Twin-Pro) · [Analyse interactive des erreurs](https://habib-projects-portfolio.vercel.app/labs/capteurs.html) · [Application](https://enose-pro-web.onrender.com) · [Tests](https://github.com/Devil-506/Enose-Digital-Twin-Pro/actions)

### 05 · CardioSignal AI — Traitement ECG
Filtrage, détection QRS, intervalles RR et variabilité du rythme. Benchmark annoté MIT-BIH : sensibilité **95,67 %**, valeur prédictive positive **95,59 %** sur 1 224 battements de référence (huit extraits, 16 minutes). [Résultats par enregistrement](https://github.com/Devil-506/CardioSignal-AI/blob/main/docs/recorded-ecg-2026-12-18.json). Validation externe sur INCART (15 extraits, 30 minutes) : sensibilité 97,47 %, VPP 93,74 %, F1 95,57 %. [Rapport externe](https://github.com/Devil-506/CardioSignal-AI/blob/main/docs/external-incart-2026-12-18.json). Évaluation algorithmique, sans validation clinique.

[Code](https://github.com/Devil-506/CardioSignal-AI) · [Laboratoire ECG](https://habib-cardiosignal-lab.onrender.com) · [Tests](https://github.com/Devil-506/CardioSignal-AI/actions)

## Autres réalisations techniques

| Projet / code | Domaine | Démonstration |
|---|---|---|
| [MOVIX](https://github.com/Devil-506/tp-imagerie) | Contrôle qualité en radiologie | [Laboratoire](https://habib-movix-lab.vercel.app) |
| [Hospital IoT Digital Twin](https://github.com/Devil-506/Hospital-IoT-Digital-Twin) | MQTT, télémétrie, défauts simulés | [Laboratoire](https://habib-hospital-iot-lab.onrender.com) |
| [BioRobotics Simulator](https://github.com/Devil-506/BioRobotics-Simulator) | Cinématique, PID, logique floue | [Laboratoire](https://habib-biorobotics-lab.onrender.com) |
| [MedPredict Maintenance](https://github.com/Devil-506/MedPredict-Maintenance) | Maintenance prédictive, RUL | [Laboratoire](https://habib-medpredict-lab.onrender.com) |
| [MedSec Lab](https://github.com/Devil-506/MedSec-Lab) | Authentification, anti-rejeu | [Laboratoire](https://habib-medsec-lab.onrender.com) |
| [MedVision AI](https://github.com/Devil-506/MedVision-AI) | CNN, Grad-CAM, BreastMNIST | [Comparaison CNN : 60,34 → 81,14 % (exploratoire)](https://github.com/Devil-506/MedVision-AI/blob/main/docs/spatial-comparison-2026-12-18.json) |
| [EdgeAI Benchmark Lab](https://github.com/Devil-506/EdgeAI-Benchmark-Lab) | Quantification et latence CPU | [FP32/INT8 : précision, taille et latence](https://github.com/Devil-506/EdgeAI-Benchmark-Lab/blob/main/docs/public-benchmark-2026-12-18.json) |
| [HealthData Interoperability](https://github.com/Devil-506/HealthData-Interoperability) | FHIR, échanges de données synthétiques | [Tests](https://github.com/Devil-506/HealthData-Interoperability/actions) |
| [Recherche documentaire biomédicale](https://github.com/Devil-506/medical-ai-assistant) | TF-IDF, robustesse aux fautes | [Résultats](https://github.com/Devil-506/medical-ai-assistant/blob/main/results.json) |
| [ConnectCare](https://github.com/Devil-506/ai_chatbot_frontend) | Interface de dialogue, Socket.IO | [Application](https://ai-chatbot-frontend-bay.vercel.app/?demo) |

Les applications Render gratuites peuvent nécessiter un démarrage à froid. Les expériences autonomes SafeWatch, DICOM, E-Nose et DocAssist ne nécessitent pas de backend.

## Résultats expérimentaux et reproductibilité

| Expérience | Résultat observé | Périmètre |
|---|---|---|
| [ECG](https://github.com/Devil-506/CardioSignal-AI) | Balanced accuracy : 97,5–100 % | 40 traces synthétiques appariées par condition |
| [Télémétrie](https://github.com/Devil-506/Hospital-IoT-Digital-Twin) | 360/360 défauts injectés détectés | 1 440 mesures simulées |
| [Anti-rejeu](https://github.com/Devil-506/MedSec-Lab) | 1/32 soumissions dupliquées acceptées | Test concurrent local |
| [Durée de vie restante](https://github.com/Devil-506/MedPredict-Maintenance/blob/main/docs/ablation-2026-12-18.json) | MAE moyenne par équipement : 6,41 contre 13,98 pour la référence basée sur l'âge | Trois flottes simulées, séparation par équipement |
| [Quantification](https://github.com/Devil-506/EdgeAI-Benchmark-Lab) | 22 079 octets INT8 contre 70 037 FP32 ; latence médiane accrue | Essai CPU, pas de benchmark Raspberry Pi |

**Vérification du 18 décembre 2026 :** [13 points d'accès HTTP sans authentification et tests navigateur réussis](https://github.com/Devil-506/Devil-506/actions/runs/50254710178). Les tests couvrent notamment le rendu des interfaces, la recherche DocAssist, les réglages du scanner et l'export CSV. Ils ne garantissent pas la disponibilité future ni la validation clinique.

## Travail collaboratif et projet de recherche

**UniFix** — plateforme de maintenance universitaire, rôles étudiant/technicien, Node.js, PostgreSQL et applications mobiles. Travail collaboratif avec Sarra Bellakhal et Olfa Boutiti ; dépôts d'équipe privés.

**NeuroGuard — proposition de PFE** — étude des signaux EEG, ECG, SpO₂ et hémodynamiques et des modèles temporels embarqués pour suivre des facteurs associés aux troubles cognitifs postopératoires. Évaluation au niveau patient, mesures de latence et revue spécialisée à réaliser.

## Compétences techniques

- **Signal et imagerie :** Python, NumPy, SciPy, traitement ECG, fenêtrage CT/DICOM, MATLAB.
- **IA et données :** scikit-learn, Keras, recherche documentaire, Ollama, ChromaDB, SQL.
- **Instrumentation et embarqué :** ESP32, IMU, MQTT, systèmes connectés, simulation.
- **Génie logiciel :** React, TypeScript, FastAPI, Node.js, Docker, GitHub Actions, tests automatisés.

## Maintenance et sécurité

[Audit des dépendances (12 manifestes)](https://github.com/Devil-506/Devil-506/actions/runs/50323694545) · [Vérification des corrections ciblées](https://github.com/Devil-506/Devil-506/actions/runs/50324409824). Des avis de sécurité restent à traiter ; ces analyses ne constituent pas une certification de sécurité.

## Cadre scientifique

Prototypes pédagogiques et de recherche, non validés cliniquement. Les résultats synthétiques et les benchmarks sont identifiés comme tels. Ne soumettez aucune donnée personnelle de santé et ne prenez aucune décision médicale à partir de ces démonstrations.

*English: final-year biomedical engineering student interested in physiological signal processing, medical imaging, embedded AI and connected health systems. The projects above provide source code, reproducible experiments and explicit limitations.*
