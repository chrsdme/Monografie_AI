#### E3. Agent AI: modelul propune urmatoarea actiune

Agentul primeste obiectivul, instructiunile, contextul, instrumentele disponibile si o bucla de actiune-feedback. El poate decide sa caute comanda, sa verifice istoricul, sa ceara o fotografie sau sa escaladeze cazul. **Autorizarea nu vine din prompt.**

```text
OBIECTIV = "Rezolva cererea de rambursare"
INSTRUMENTE = [cauta_comanda, verifica_politica,
               cere_dovezi, pregateste_rambursare,
               aplica_in_sandbox, verifica_rezultat, trimite_confirmare, escaladeaza]
CONTEXT = [cerere, rezultate_verificate, actiuni_anterioare]

REPETA maximum 12 pasi:
    actiune = MODEL.alege_urmatorul_pas(OBIECTIV, CONTEXT, INSTRUMENTE)
    DACA NU DISPATCHER.valideaza_identitate_acces_argumente(actiune): escaladeaza(); OPRESTE
    DACA actiune == aplica_in_sandbox:
        DACA NU pregatire_verificata_si_aprobata(): escaladeaza(); OPRESTE
        DACA NU eligibilitate_dovezi_moneda_RON_si_suma_intre_0_exclusiv_si_100(): escaladeaza(); OPRESTE
        operatie = rezerva_atomic_operatia_de_business_si_suma()
        DACA operatie.conflict_sau_neeligibila: escaladeaza(); OPRESTE
        rezultat = reconciliaza_sau_aplica_in_sandbox(operatie, cheie_persistenta)
        DACA rezultat.unknown: salveaza_si_escaladeaza(); OPRESTE
        DACA rezultat.esuat: raporteaza_esec(); OPRESTE
    ALTFEL DACA actiune == trimite_confirmare:
        DACA NU rezultat_confirmat_independent_si_mesaj_autorizat(): escaladeaza(); OPRESTE
        rezultat = trimite_o_singura_data()
    ALTFEL: rezultat = DISPATCHER.executa_doar_actiunea_autorizata(actiune)
    CONTEXT.adauga(rezultat)
    DACA asteptam_clientul: salveaza_starea(); OPRESTE_TEMPORAR
    DACA criterii_finale_verificate_independent: OPRESTE
ALTFEL: escaladeaza_pentru_limita_de_pasi()
```

O bucla `REPETA` nu defineste singura un agent: conteaza daca modelul poate alege dinamic actiunile. Dispatcher-ul din aplicatie trebuie sa valideze argumentele, permisiunile, limitele si rezultatele.

**Trei cazuri:** 62 RON cu dovezi complete -> pregatire si verificare a operatiunii; 350 RON -> escalare fara plata; lipsa dovezii -> solicitare de clarificari si stare `WAITING_CUSTOMER`. Reincercarea unui API dupa timeout cere mai intai reconcilierea tranzactiei, ca sa nu rambursam de doua ori.

Pregatirea nu acorda drept de aplicare. Dispatcher-ul obtine valorile si eligibilitatea din surse autoritative, verifica aprobarea legata de parametri si nu lasa modelul sa aleaga cheia financiara. Toate efectele din exemplu sunt simulate. O confirmare de client se emite numai dupa reconcilierea operatiei.

