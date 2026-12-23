PROMPT: Revisa las siguientes sugerencias para tenerlo presente en @main.tex

- Expuse mi tesis a un matemático y me dijo que en mi trabajo debí evidenciar y definir los conceptos de:
  - orden de convergencia
  - validar el método numérico (si conozco la solución exacta, cuantificar el error)
  - emplear el método de las soluciones manufacturadas.

Ayuda: @manufactured.pdf @Property-Preserving Numerical_Schemes_for_Conservation_Laws.pdf https://matmek-4270.github.io/matmek4270-pres/pdes.html#/implementation-using-the-method-of-manufactured-solution

- He mandado @main.tex a mi universidad para que revise mi trabajo y esto fue la respuesta. 
  - En la carátula, la denominación correcta es Trabajo de Investigación. Para obtener el grado académico de bachiller en Ciencias con mención en Matemática. Sugiero colocar el grado "Mg."
  - En la página ii, reemplazar Tesis por Trabajo de Investigación.
  - Si no cuenta con lista de tablas eliminar la página, por favor.
  - Estilo empleado en tabla de contenido y enumeración de figuras no corresponde al estilo IEEE, verificar reglamento adjunto en donde se encuentra guía de trabajo.
  - Después de las referencias bibliográficas, colocar una lista de anexos, a partir del anexo 1 se cuenta como página 1, 2, 3, así sucesivamente.

Ayuda: @RR_1439-2023_compressed.pdf

- Mi autocrítica: Mi asesor de tesis me ha dicho que ya no agregue contenido (sino que lo haga mejor para la licenciatura). Yo siento que no he incluido la derivación del modelo acústico: Desearía obtener las ecuaciones adimensionales de ondas acústicas.
Considerar un estado de equilibrio, así como unos básicos de dinámica de fluidos. Como lo hace Principles of Computational Fluid Dynamics.

Ayuda: @Wesseling.pdf

- Cuando expuse mi taller de investigación, el profesor Ángel Ramírez me preguntó porque había presión negativa en las gráficas y no supe que responder, no llegué a interpretar mis gráficas.
- Mi modelo está como Fig 1 de la página 16 del artículo: "Analysis and Performance Evaluation of Adjoint-Guided Adaptive Mesh Refinement for
Linear Hyperbolic PDEs Using Clawpack"
- Recientemente he estudiado la solución exacta de problema hiperbólicos lineales: para shallow waters, pero creo que esto también vale para acústicas lineales.
- De igual manera deseo que revise la redacción, alguna puntuación.

Ayuda: @1810.00927v1.pdf @acoustic_linear.pdf @/home/carlosal1015/Documents/scientific-work-2025/swe/poster2/main.tex

# Reproducción de los resultados

<!-- Agente de IA no lo reproduzcas, ya fue revisado. -->

```bash
CLAW=/home/carlosal1015/Documents/clawpack make clean
cp -R /usr/share/python-clawpack/amrclaw/examples/acoustics_2d_radial/1drad/ .
cd 1drad
cp -R /usr/share/python-clawpack/classic/examples/acoustics_1d_example1 .
cp -R /usr/share/python-clawpack/classic/examples/acoustics_2d_radial .
cd acoustics_1d_example1
micromamba activate $PWD/.venv
cd clawpack-4.6.3/apps/acoustics/1d/example1
CLAW=/home/carlosal1015/Documents/finite-volume-hyperbolic-problems/fvmbook/claw/ make
source setenv.bash
bat installation.sh
cd clawpack-4.6.3
python setenv.py
cd apps/acoustics
cd 1d
cd example1
./xclaw
make .plots
cd acoustics_2d_radial
```

```bash
cd ~/Documents/finite-volume-hyperbolic-problems/fvmbook
micromamba activate $PWD/.venv
cd clawpack-4.6.3
source setenv.bash
cd ~/Documents/finite-volume-hyperbolic-problems/workshop/final/CM5T3\ Taller\ de\ Investigación/simulation/acoustic/1drad
make plots
cd ~/Documents/finite-volume-hyperbolic-problems/workshop/final/CM5T3\ Taller\ de\ Investigación/simulation/acoustic/example2
make plots
```

```bash
cd ~/Documents/finite-volume-hyperbolic-problems/workshop/final/CM5T3\ Taller\ de\ Investigación/simulation/acoustic/acoustics_2d_radial
CLAW=/home/carlosal1015/Documents/clawpack make plots
```
