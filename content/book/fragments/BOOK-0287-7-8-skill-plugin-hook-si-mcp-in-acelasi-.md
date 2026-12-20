### 7.8. Skill, plugin, hook si MCP in acelasi exemplu

Un skill descrie un procedeu reutilizabil, de exemplu cum verifici receptia unei modificari de documentatie. Un plugin distribuie componente pentru un client. Un hook se declanseaza la un eveniment configurat, iar un server MCP ofera clientului capabilitati prin protocol. Poti pastra verificarea din laborator ca script apelat manual. Un skill ii explica agentului cand sa o ceara, iar un hook poate cere rularea ei dupa un eveniment potrivit. Adauga MCP cand ai o resursa externa concreta de consultat [S125, S126].

Incepe cu un skill care nu modifica fisiere. Verifica doua cereri potrivite, de pilda "verifica linkul catre runbook" si "confirma testul din README", si doua cereri apropiate care trebuie sa ramana in afara lui. Skill++ studiaza interferenta dintre descrierile skillurilor, inclusiv cazurile in care unul nou preia cereri destinate altuia. Dupa instalarea unui plugin, verifica inventarul componentelor active si repeta probele. Inlatura pachetul daca nu mai serveste sarcinii [S138].

