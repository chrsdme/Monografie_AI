### 19.8. Recuperare dupa un pas intrerupt

Imagineaza-ti ca sesiunea se termina dupa editarea README, inainte de test. La reluare, verifica revizia si diff-ul. Daca editarea este deja prezenta, ruleaza testul inainte sa ceri o noua editare. Daca a ramas o propunere veche, leaga un nou verdict de versiunea curenta. Urma de executie trebuie sa faca vizibil locul intreruperii.

Pentru un incident, separa simptomul de cauza. "Testul a esuat" este simptomul. "Agentul a citit directorul gresit dupa reluare" poate fi cauza. Doua lucrari propun taxonomii pentru defecte agentice si erori care se propaga intre module. Relatarea LangChain despre trierea problemelor de build este un exemplu din propria infrastructura. Intr-un exercitiu local, trierea produce o propunere inspectabila si o proba de regresie [S135, S155, S156].

