### 2.6. Cum invata o retea neuronala

O retea neuronala este o functie parametrizata. In antrenare, ea produce predictii, o functie de pierdere masoara abaterea fata de obiectiv, iar un algoritm de optimizare ajusteaza parametrii. Pentru un exemplu simplu, folosim y = wx + b. Daca x = 2, valoarea tinta este 6, w = 1 si b = 0, predictia este 2. Pierderea patratica este 16. Derivata pierderii fata de w este -16, iar fata de b este -8. Un pas de gradient descent cu rata de invatare 0.1 duce la w = 2.6 si b = 0.8. Pentru acest exemplu, noua predictie este 6. Acesta este un calcul ilustrativ cu un singur exemplu, nu dovada ca modelul generalizeaza.

In retelele cu mai multe straturi, backpropagation calculeaza gradientii prin regula lantului; optimizatorul ii foloseste pentru actualizarea parametrilor. Cele doua operatii nu sunt sinonime. Un set separat de validare ajuta la detectarea overfitting-ului: reteaua poate invata foarte bine exemplele de antrenare fara sa se descurce la exemple noi. Un set de test pastrat separat este util pentru evaluarea finala. [S60, S61].

