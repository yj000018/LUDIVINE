# Note audio — interprétation corrigée, source conservée

Le [reçu mesuré](AUDIO-RESIDUAL-2026-10-13.json) concerne seulement
`assets/New Audio Note.mov`, dont les octets ont déjà été comparés à la
source native connue. Le Markdown historique reste inchangé.

| Mention historique | Contrôle indépendant | Portée |
|---|---|---|
| « son indistinct détecté » | Tous les échantillons décodés par FFmpeg et macOS AVFoundation sont exactement nuls | Silence numérique dans ce conteneur ; aucune parole ni son indistinct démontré |
| « mai 2024 » / `2024-05-05` | Métadonnées du conteneur : `2016-08-06T01:25:23Z`, avec une date locale cohérente | La date de 2024 n'est pas établie par la source ; une métadonnée ne certifie pas à elle seule la date réelle d'enregistrement |
| « 3 secondes » | Flux déclaré : 3,156689 secondes | Arrondi cohérent ; les décodeurs traitent différemment les échantillons de priming/padding |

FFmpeg fournit 139 264 valeurs de canaux, AVFoundation 135 040 ; les deux
ensembles sont entièrement nuls, sans valeurs non finies. Les différences
de longueur ne sont pas masquées et ne modifient pas le constat de silence.
Le reçu conserve les empreintes du conteneur et de la note, les métriques
et l'empreinte du PCM de chaque lecture.

La note existante est donc une note de statut, pas une transcription
vérifiée. Aucun texte parlé ne peut être récupéré à partir des échantillons
observés. Si une parole était attendue, la seule pièce nécessaire est une
**autre version audible de cette même note**, identifiée par sa source et son
empreinte ; l'intention d'un enregistrement antérieur n'est pas déduite du silence.

Lecture indépendante locale, sans service de transcription ni transfert :

```bash
python3 -B _meta/verify_residual_evidence.py
swift -module-cache-path /tmp/ludivine-module-cache \
  _meta/inspect_audio_native.swift 'assets/New Audio Note.mov'
```

AVFoundation peut nécessiter l'accès aux services de décodage de macOS hors
du sandbox du terminal. Un échec de ce service ne signifie pas que le fichier
source est manquant ; la lecture FFmpeg reste séparée et vérifiable.
