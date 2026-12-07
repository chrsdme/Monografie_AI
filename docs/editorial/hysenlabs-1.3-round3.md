# Runda 3 - integrare peste editia 1.2.11

Baza: 22feb7e34bd33e3219d867742f7c9bef6897a116. Runda 2: e689ce27d448580cbb2d47bbfe390ca725e88a62. Reaplicare fara suprapuneri a 14 fragmente modificate; BOOK-0272 pentru studiul 21.11; BOOK-0271 ramane changelog-ul publicat. Manifestul si manuscrisul ambelor intrari verificate SHA-256; dimensiunile bloburilor din arborele Git au fost folosite pentru reconstructia fragmentelor. SHA-256 rezultat: a92b897cd3fddf4013fa2d6fe9fe29a3872568d70ae0a52fdc865c29144226bf. 272 fragmente, 99 referinte, ASCII.

## Lectii consultate

Extrase din corpul celor 14 lectii, nu lectura integrala sau reproducerea experimentelor. S60 indica sursa secundara generala; linkurile de mai jos identifica lectiile. Surse primare noi: S93-S99. Identificatorii S100+ nu sunt acceptati inca de generator, deci nu au fost introdusi.

| Lectie | Destinatie |
|---|---|
| [07-ai-coding/01-tool-forms](https://hysenlabs.com/course/07-ai-coding/01-tool-forms) | 21.2 |
| [07-ai-coding/02-context-rules](https://hysenlabs.com/course/07-ai-coding/02-context-rules) | 15.2 |
| [07-ai-coding/03-workflow](https://hysenlabs.com/course/07-ai-coding/03-workflow) | 21.2 |
| [08-neural-nets/01-linear-regression](https://hysenlabs.com/course/08-neural-nets/01-linear-regression) | 2.6 |
| [08-neural-nets/02-gradient-descent](https://hysenlabs.com/course/08-neural-nets/02-gradient-descent) | 2.6 |
| [08-neural-nets/04-pytorch](https://hysenlabs.com/course/08-neural-nets/04-pytorch) | 2.6 |
| [08-neural-nets/05-digits](https://hysenlabs.com/course/08-neural-nets/05-digits) | 2.6 |
| [08-neural-nets/06-overfitting](https://hysenlabs.com/course/08-neural-nets/06-overfitting) | 2.6 |
| [09-transformer/03-heads-positions](https://hysenlabs.com/course/09-transformer/03-heads-positions) | 2.7 |
| [09-transformer/04-gpt](https://hysenlabs.com/course/09-transformer/04-gpt) | 2.7 |
| [09-transformer/07-from-gpt-to-llm](https://hysenlabs.com/course/09-transformer/07-from-gpt-to-llm) | 2.9 |
| [10-finetune-deploy/01-when-to-finetune](https://hysenlabs.com/course/10-finetune-deploy/01-when-to-finetune) | 2.9, 8.13 |
| [10-finetune-deploy/03-lora-qwen](https://hysenlabs.com/course/10-finetune-deploy/03-lora-qwen) | 2.9 |
| [11-capstone/01-project](https://hysenlabs.com/course/11-capstone/01-project) | 22.11 |

Decizii: distributia uniforma nu este o conditie initiala obligatorie; LayerNorm cu parametri invatabili nu garanteaza medie zero/varianta unu; RoPE nu garanteaza lungime nelimitata; fine-tuning necesita teste de regresie; regulile AGENTS.md nu sunt sandbox. Nu sunt generalizate rezultatele numerice ale cursului.

Raportul rundei 2 si hashurile sale sunt dovezi istorice, anterioare acestei reconcilieri. Build-ul complet, traducerea integrala, auditul lexiconului si site-ul bilingv raman nefinalizate. Fara modificari ale arhivelor istorice sau metadatelor editiei curente.
