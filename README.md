# Habib Lahmar | Biomedical Engineering

Final-year engineering student · Innovative Health Technologies (TIS) · ISTMT, Tunis, Tunisia

**Génie biomédical · IA appliquée à la santé · Instrumentation · Systèmes embarqués**

I develop research and educational prototypes at the intersection of physiological signal processing, medical imaging, connected instrumentation and software engineering.

[**Portfolio en français · live demonstrations and research evidence**](https://habib-projects-portfolio.vercel.app)

## Selected engineering projects

| Project | Technical focus | Demonstration / verification |
|---|---|---|
| [SafeWatch](https://github.com/Devil-506/safewatch) | Wearable IMU, ESP32, IoT, temporal ML | [Signal-loss lab](https://habib-projects-portfolio.vercel.app/labs/mouvement.html) · [Web application](https://safewatch-kcma.vercel.app) · [CI](https://github.com/Devil-506/safewatch/actions) |
| [DICOM](https://github.com/Devil-506/DICOM) | CT windowing, Hounsfield units, radiograph benchmark | [Web demo](https://dicom-ten.vercel.app) · [CI](https://github.com/Devil-506/DICOM/actions) |
| [E-Nose Digital Twin](https://github.com/Devil-506/Enose-Digital-Twin-Pro) | Sensor simulation, supervised ML, ESP32 firmware | [Error-analysis lab](https://habib-projects-portfolio.vercel.app/labs/capteurs.html) · [Web application](https://enose-pro-web.onrender.com) · [CI](https://github.com/Devil-506/Enose-Digital-Twin-Pro/actions) |
| [CardioSignal AI](https://github.com/Devil-506/CardioSignal-AI) | ECG filtering, QRS detection, HRV | [Live ECG laboratory](https://habib-cardiosignal-lab.onrender.com) · [CI](https://github.com/Devil-506/CardioSignal-AI/actions) |
| [MOVIX](https://github.com/Devil-506/tp-imagerie) | Radiology quality-control teaching simulator | [Live laboratory](https://habib-movix-lab.vercel.app) · [CI](https://github.com/Devil-506/tp-imagerie/actions) |
| [DocAssist](https://github.com/Devil-506/DocAssist) | Local document intelligence, retrieval, source attribution | [Public retrieval lab](https://habib-docassist-lab.vercel.app) · [CI](https://github.com/Devil-506/DocAssist/actions) |
| [Document retrieval benchmark](https://github.com/Devil-506/medical-ai-assistant) | French typo-robust TF-IDF benchmark | [Reproducible tests](https://github.com/Devil-506/medical-ai-assistant/actions) |
| [ConnectCare](https://github.com/Devil-506/ai_chatbot_frontend) | React, Socket.IO, educational dialogue interface | [Web demo](https://ai-chatbot-frontend-bay.vercel.app) |

## Experimental evidence

| Experiment | Observed result | Scope |
|---|---|---|
| ECG window sensitivity | 100% to 97.5% balanced accuracy, 20 s vs 8 s | 40 paired synthetic traces per condition |
| Hospital telemetry | 360/360 injected fault samples detected | 1,440 simulated readings |
| Replay protection | 1 of 32 concurrent duplicate submissions accepted | Local receiver test |
| Equipment remaining life | MAE 5.90–7.40 vs constant baseline 26.60–27.38 time steps | Three simulated fleets, device-level holdout |
| Edge inference | INT8 weights 22,079 vs FP32 70,037 bytes; median latency increased | Single CPU trial; not a Raspberry Pi benchmark |

Each result is linked to its implementation and validation report in the corresponding repository. These experiments are not clinical performance claims.

## Cloud-hosted engineering laboratories

| Laboratory | Interactive application | Source |
|---|---|---|
| Hospital telemetry | [Open dashboard](https://habib-hospital-iot-lab.onrender.com) | [Code](https://github.com/Devil-506/Hospital-IoT-Digital-Twin) |
| Robotics and control | [Open dashboard](https://habib-biorobotics-lab.onrender.com) | [Code](https://github.com/Devil-506/BioRobotics-Simulator) |
| Secure telemetry | [Open dashboard](https://habib-medsec-lab.onrender.com) | [Code](https://github.com/Devil-506/MedSec-Lab) |
| Predictive maintenance | [Open dashboard](https://habib-medpredict-lab.onrender.com) | [Code](https://github.com/Devil-506/MedPredict-Maintenance) |

Render free-tier applications may need time to wake up. All laboratories use synthetic data; do not submit patient information.

## Additional engineering laboratories

[Hospital IoT](https://github.com/Devil-506/Hospital-IoT-Digital-Twin) · [Medical vision](https://github.com/Devil-506/MedVision-AI) · [Edge AI](https://github.com/Devil-506/EdgeAI-Benchmark-Lab) · [Security](https://github.com/Devil-506/MedSec-Lab) · [Biorobotics](https://github.com/Devil-506/BioRobotics-Simulator) · [Predictive maintenance](https://github.com/Devil-506/MedPredict-Maintenance) · [FHIR interoperability](https://github.com/Devil-506/HealthData-Interoperability)

## Collaborative work and research direction

**UniFix** — university maintenance management, role-based workflows, Node.js and PostgreSQL. Collaborative project with Sarra Bellakhal and Olfa Boutiti; source repositories remain private.

**NeuroGuard (proposed final-year research)** — investigation of intraoperative physiological signals (EEG, ECG, SpO₂ and hemodynamics) and embedded temporal models for monitoring factors associated with postoperative cognitive disorders. Patient-level evaluation, latency benchmarking and specialist review are planned, not completed.

## Engineering evidence and limitations

- Automated tests and reproducible experiments are linked above.
- DocAssist's complete local application is published in its own repository; the public sandbox uses deterministic lexical retrieval over sample policies and does not run Ollama.
- SafeWatch rejects incompatible inference features; its original training transformation must be recovered before model predictions are enabled.
- E-Nose includes simulated data; physical sensor performance requires separate validation.
- Medical prototypes are educational/research systems, not clinically validated diagnostic devices.

## À propos

Élève ingénieur en dernière année à l’ISTMT, je souhaite approfondir le traitement du signal biomédical, l’intelligence artificielle et les systèmes de santé connectés dans le cadre d’un Master. Mes projets privilégient la reproductibilité, la sécurité des données et l’évaluation expérimentale.
