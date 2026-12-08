#### E2. Workflow AI: modelul ajuta in etape delimitate

```text
LA primirea unui email:
    intentie, order_id = AI.extrage_date(email)
    DACA order_id_lipseste: solicita_completare(); OPRESTE
    DACA NU identitate_si_acces_verificate(): respinge(); OPRESTE
    comanda = cauta_comanda_autorizata(order_id)
    DACA NU dovezi_complete(): solicita_completare(); OPRESTE
    DACA NU eligibila(comanda) SAU moneda != RON
         SAU NU (0 < suma <= 100) SAU NU aprobare_conforma_politicii():
         escaladeaza(); OPRESTE
    operatie = rezerva_atomic_operatia_de_business(comanda, intentie, parametri)
    DACA operatie.conflict_sau_neeligibila: escaladeaza(); OPRESTE
    rezultat = reconciliaza_sau_aplica_in_sandbox(operatie, cheie_persistenta)
    DACA rezultat.confirmat:
        text = AI.redacteaza_confirmare(rezultat)
        DACA confirmare_valida_si_autorizata(text, rezultat): trimite_o_singura_data(text)
    ALTFEL DACA rezultat.unknown: salveaza_si_escaladeaza(); OPRESTE
    ALTFEL: raporteaza_esec(); OPRESTE
```

AI interpreteaza emailul si redacteaza un mesaj, dar nu alege liber traseul complet. Workflow-ul poate avea ramificatii, etape paralele si rutare cu AI fara a deveni automat un agent.

Suma, moneda, eligibilitatea si operatia autorizata provin din sistemele de evidenta, nu din interpretarea modelului. Controalele financiare sunt aceleasi ca in E1; simulatorul nu efectueaza plati reale.

