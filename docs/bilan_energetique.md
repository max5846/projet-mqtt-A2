\# 🔋 Bilan énergétique et éco-conception — Smart House E203



\## 1. Profil de consommation



D’après le cahier des charges, le système complet consomme environ \*\*500 mA\*\* sous 5 V.



| Composant | Courant (mA) | Tension (V) | Puissance (mW) |

|---|---|---|---|

| Arduino UNO R4 WiFi | 50 | 5 | 250 |

| BME680 | 12 | 3.3 | 40 |

| HC-SR04 (PIR) | 0.05 | 5 | 0.25 |

| Buzzer | 30 | 5 | 150 |

| Servomoteur SG90 (pointe) | 250 | 5 | 1250 |

| Caméra (Arducam) | 200 | 5 | 1000 |

| LEDs (5 × 20 mA) | 100 | 5 | 500 |

| \*\*Total (pointe)\*\* | \*\*\~642\*\* | — | \*\*\~3190\*\* |

| \*\*Total (moyenne)\*\* | \*\*\~500\*\* | — | \*\*\~2500\*\* |



> 📌 Le servomoteur ne tourne que par impulsions (ventilation), et la caméra est en veille la plupart du temps. La consommation \*\*moyenne\*\* est donc plus proche de 500 mA que du total en pointe.



\## 2. Autonomie sur batterie



Hypothèse : batterie \*\*5 V / 2000 mAh\*\* (ou 3.7 V / 2600 mAh + régulateur 5 V).



$$T\_{autonomie} = \\frac{Capacité}{Courant\\ moyen} = \\frac{2000\\ mAh}{500\\ mA} = 4\\ h$$



→ \*\*4 heures d’autonomie\*\* sans recharge solaire.



\## 3. Production solaire



Hypothèse : panneau \*\*6 V / 2 W\*\*, ensoleillement moyen \*\*4 h/jour\*\* (France).



$$E\_{produite} = P \\times t = 2\\ W \\times 4\\ h = 8\\ Wh/jour$$



Consommation journalière :



$$E\_{consommée} = 5\\ V \\times 0.5\\ A \\times 24\\ h = 60\\ Wh/jour$$



→ \*\*Le panneau seul ne suffit pas\*\* pour une autonomie 24 h/24. Il faut :



\- soit \*\*réduire la consommation\*\* (veille, caméra sur événement),

\- soit \*\*augmenter le panneau\*\* (6 V / 10 W → 40 Wh/jour),

\- soit \*\*accepter une autonomie partielle\*\* (le système fonctionne surtout la journée).



\## 4. Stratégies d’éco-conception mises en place



| Stratégie | Mise en œuvre | Gain estimé |

|---|---|---|

| \*\*Veille des capteurs\*\* | BME680 en mode forcé 1 mesure/5 s | −30 mA |

| \*\*Caméra sur événement\*\* | Flux activé seulement si alarme | −150 mA |

| \*\*LEDs éteintes par défaut\*\* | Allumage uniquement sur alerte | −80 mA |

| \*\*Publication MQTT toutes les 5 s\*\* | Pas de flux continu | −20 mA |

| \*\*Servo uniquement si T > seuil\*\* | Impulsions courtes | −200 mA (moyenne) |

| \*\*Alimentation solaire\*\* | Recharge batterie en journée | +8 Wh/jour |

| \*\*Mode basse consommation Arduino\*\* | `sleep` entre mesures (à implémenter) | −20 mA |



→ Avec ces optimisations, la consommation moyenne passe de \*\*\~500 mA\*\* à \*\*\~150-200 mA\*\*, ce qui porte l’autonomie à \*\*10-13 h\*\* sur batterie 2000 mAh.



\## 5. Choix matériels justifiés



| Composant | Choix | Justification |

|---|---|---|

| Arduino UNO R4 WiFi | Faible consommation, Wi-Fi intégré | Évite un module Wi-Fi externe |

| BME680 | 12 mA, 4-en-1 | Remplace 4 capteurs séparés |

| HC-SR04 | 50 µA en veille | Très faible consommation |

| Servo SG90 | 250 mA en pointe | Faible couple suffisant pour ventilation |

| Batterie Li-ion 2000 mAh | Rechargeable | Évite les piles jetables |

| Panneau 6 V / 2 W | Suffisant pour recharge d’appoint | Compromis taille/coût |



\## 6. Limites et améliorations futures



\- \*\*Panneau solaire\*\* : 2 W insuffisant pour 24 h/24 → passer à 10 W ou réduire la consommation.

\- \*\*Veille profonde\*\* : implémenter `sleep` Arduino entre les mesures (gain \~20 mA).

\- \*\*Caméra\*\* : activer uniquement sur détection PIR (gain \~150 mA).

\- \*\*MQTT\*\* : utiliser QoS 0 pour les mesures (moins de retransmissions).



\## 7. Conclusion



Le système est \*\*conçu pour être économe\*\* (capteurs basse consommation, veille, publication espacée) et \*\*partiellement autonome\*\* grâce au solaire. Avec les optimisations listées, il peut atteindre \*\*10-13 h d’autonomie\*\* sur batterie, et \*\*recharger en journée\*\* via le panneau. Le bilan énergétique complet est fourni dans `docs/bilan\_energetique.md`.

