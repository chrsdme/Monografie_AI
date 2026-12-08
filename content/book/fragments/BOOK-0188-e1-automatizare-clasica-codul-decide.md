#### E1. Automatizare clasica: codul decide

```text
LA primirea unei cereri:
    DACA NU identitate_si_acces_verificate(): respinge(); OPRESTE
    comanda = obtine_comanda_autorizata()
    DACA NU dovezi_complete(): solicita_completare(); OPRESTE
    DACA NU eligibila(comanda) SAU moneda != RON
         SAU NU (0 < suma <= 100) SAU NU aprobare_conforma_politicii():
         escaladeaza(); OPRESTE
    operatie = rezerva_atomic_operatia_de_business(comanda, intentie, parametri)
    DACA operatie.conflict_sau_neeligibila: escaladeaza(); OPRESTE
    rezultat = reconciliaza_sau_aplica_in_sandbox(operatie, cheie_persistenta)
    DACA rezultat.confirmat: confirma_o_singura_data(rezultat)
    ALTFEL DACA rezultat.unknown: salveaza_si_escaladeaza(); OPRESTE
    ALTFEL: raporteaza_esec(); OPRESTE
```

Nu exista un LLM. Ramificatiile sunt programate, iar operatiile cu efect extern sunt controlate in cod. Daca datele sunt standardizate si regulile suficiente, aceasta poate fi alegerea potrivita.

Functiile reprezinta contracte didactice, nu cod executabil. Rezervarea atomica impiedica doua cereri distincte sa creeze aceeasi operatie si verifica suma ramasa eligibila. Un rezultat UNKNOWN nu declanseaza o noua plata; reconcilierea se face cu sistemul de evidenta. Confirmarea clientului este o operatie separata, deduplicata si bazata pe un rezultat confirmat.

