### 11.11. Unde sta controlul si unde ruleaza unealta

Urmareste doua trasee in arhitectura din capitol: cererea de actiune si dovada rezultatului. Controlerul leaga actiunea de regula si de aprobarea aplicabila. Mediul de executie limiteaza comanda si accesul ei. Verificatorul citeste rezultatul din repo sau din serviciul care il detine, iar jurnalul leaga evenimentele prin ID. Un controler poate trai in acelasi mediu cu runner-ul sau separat. Separarea ajuta la pastrarea starii cand runner-ul dispare, dar aduce cost de transfer, autentificare si sincronizare. Alege dupa resursele pe care trebuie sa le protejezi, cum se reia o rulare si cine opereaza fiecare componenta [S130, S131].

