"""Generador actualizado de pd3.tex sin negritas, redacción compacta y con minted y figuras."""

import os

header = r"""% arara: clean: {
% arara: --> extensions:
% arara: --> ['aux', 'log', 'out', 'pdf']
% arara: --> }
% arara: lualatex: {
% arara: --> shell: yes,
% arara: --> draft: yes,
% arara: --> interaction: batchmode
% arara: --> }
% arara: lualatex: {
% arara: --> shell: yes,
% arara: --> draft: no,
% arara: --> interaction: batchmode
% arara: --> }
% arara: clean: {
% arara: --> extensions:
% arara: --> ['aux', 'log', 'out']
% arara: --> }
\input{preamble}

\begin{document}

\noindent\parbox[c]{.18\textwidth}{\includegraphics[width=2.8cm]{logouni}}\hfill
\parbox[c]{1\textwidth}{\raggedright%
	{\large\textbf{Universidad Nacional de Ingeniería} \par\smallskip}
	{\large\textbf{Facultad de Ciencias} \par\smallskip}
	{\large\textbf{Escuela Profesional de Matemática}\hfil\qquad\qquad\qquad\textbf{Ciclo 2026-II}}
}

\begin{center}\bfseries\large
	Práctica Dirigida N$^{\circ}$3 de Estadística Inferencial (CM 2H2)
\end{center}

\vspace{-0.5cm}

\hrulefill
\vspace{-2.5mm}

\rule{16.5cm}{0.8mm}

\begin{questions}

	% =========================================================================
	% BLOQUE 1: INTERVALOS DE CONFIANZA PARA LA MEDIA POBLACIONAL
	% =========================================================================

	\question % Devore (2008) — Altura preferida de teclado (Varianza conocida)
	El artículo \emph{Studies on Ergonomically Designed Alphanumeric Keyboards} reporta sobre un estudio de la altura preferida de un teclado experimental con soporte ergonómico para antebrazo y muñeca. Se seleccionó una muestra aleatoria de $31$ mecanógrafos y se determinó la altura preferida de cada uno. La altura promedio muestral resultante fue de $80\text{ cm}$. Suponiendo que la altura preferida sigue una distribución normal y que la desviación estándar poblacional es conocida e igual a $\sigma = 2\text{ cm}$, obtenga un intervalo de confianza del $95\%$ para $\mu$, la verdadera altura promedio poblacional.

	\begin{solution}
		Para la variable aleatoria $X \sim \mathcal{N}(\mu, \sigma^2)$ con desviación estándar conocida $\sigma = 2\text{ cm}$ y muestra de tamaño $n = 31$, la media muestral observada es $\overline{x} = 80\text{ cm}$. Dado que la varianza poblacional es conocida, el estadístico pivotal es la normal estándar $Z = \frac{\overline{X} - \mu}{\sigma / \sqrt{n}} \sim \mathcal{N}(0, 1)$. Para un nivel de confianza del $95\%$ ($\alpha = 0.05$), el valor crítico bilateral corresponde a $z_{0.975} = 1.96$, lo cual produce un margen de error:
		\[
			E = z_{0.975} \frac{\sigma}{\sqrt{n}} = 1.96 \cdot \frac{2}{\sqrt{31}} \approx 0.7040\text{ cm}.
		\]
		En consecuencia, el intervalo de confianza bilateral resulta:
		\[
			\text{IC}_{0.95}(\mu) = \left[ 80 - 0.7040, \; 80 + 0.7040 \right] = [79.2960, \; 80.7040]\text{ cm},
		\]
		por lo que se concluye con un $95\%$ de confianza que la verdadera altura promedio poblacional se sitúa entre $79.30\text{ cm}$ y $80.70\text{ cm}$.

		\begin{center}
			\includegraphics[width=0.65\textwidth]{pd3_assets/fig_p1.pdf}
		\end{center}
		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd3_assets/p1.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd3_assets/p1.txt}
	\end{solution}

	\question % Devore (2008) — Voltaje de ruptura (Muestra grande, varianza desconocida)
	El voltaje de ruptura de corriente alterna de un líquido aislante indica su rigidez dieléctrica. Una muestra aleatoria de $n = 48$ observaciones de voltaje de ruptura de un circuito particular en condiciones controladas entregó un promedio muestral de $\overline{x} = 54.7\text{ kV}$ y una desviación estándar muestral de $s = 5.23\text{ kV}$. Obtenga un intervalo de confianza con un nivel del $95\%$ para la media poblacional $\mu$ del voltaje de ruptura.

	\begin{solution}
		Puesto que el tamaño muestral $n = 48 > 30$ es grande, por el Teorema del Límite Central y el Teorema de Slutsky, el estadístico estandarizado converge en distribución a una normal estándar $Z = \frac{\overline{X} - \mu}{S / \sqrt{n}} \xrightarrow{d} \mathcal{N}(0, 1)$. Con un nivel de confianza del $95\%$, el cuantil crítico es $z_{0.975} = 1.96$. El error estándar estimado es $\widehat{\text{SE}}(\overline{X}) = \frac{s}{\sqrt{n}} = \frac{5.23}{\sqrt{48}} \approx 0.7549\text{ kV}$, dando lugar a un margen de error $E = 1.96 \cdot 0.7549 \approx 1.4796\text{ kV}$. De este modo, el intervalo asintótico es:
		\[
			\text{IC}_{0.95}(\mu) = [54.7 - 1.4796, \; 54.7 + 1.4796] = [53.2204, \; 56.1796]\text{ kV}.
		\]
		Se concluye con un $95\%$ de confianza que el voltaje medio poblacional de ruptura oscila entre $53.22\text{ kV}$ y $56.18\text{ kV}$.

		\begin{center}
			\includegraphics[width=0.65\textwidth]{pd3_assets/fig_p2.pdf}
		\end{center}
		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd3_assets/p2.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd3_assets/p2.txt}
	\end{solution}

	\question % Lind et al. (2012) — Desgaste de llantas (Muestra pequeña, varianza desconocida, t-Student)
	Un fabricante de llantas desea investigar la durabilidad y seguridad de su producto insignia. Una muestra aleatoria de $n = 10$ neumáticos sometidos a un recorrido de prueba de $50\,000\text{ millas}$ reveló una media muestral de $\overline{x} = 0.32\text{ pulgadas}$ de dibujo (cuerda restante) con una desviación estándar muestral de $s = 0.09\text{ pulgadas}$. Sabiendo que la durabilidad se distribuye normalmente, construya un intervalo de confianza del $95\%$ para la media poblacional $\mu$.

	\begin{solution}
		Asumiendo normalidad en la variable $X$ con varianza desconocida y tamaño muestral pequeño $n = 10$, el estadístico pivotal exacto sigue una distribución $t$ de Student con $n - 1 = 9$ grados de libertad, $T = \frac{\overline{X} - \mu}{S / \sqrt{n}} \sim t_9$. Para un nivel de confianza del $95\%$ ($\alpha = 0.05$), el valor crítico bilateral es $t_{9, \; 0.975} = 2.2622$. El margen de error resultante es:
		\[
			E = t_{9, \; 0.975} \frac{s}{\sqrt{n}} = 2.2622 \cdot \frac{0.09}{\sqrt{10}} \approx 0.06438\text{ pulgadas}.
		\]
		Por consiguiente, el intervalo de confianza exacto es:
		\[
			\text{IC}_{0.95}(\mu) = [0.32 - 0.06438, \; 0.32 + 0.06438] = [0.2556, \; 0.3844]\text{ pulgadas},
		\]
		asegurando con un $95\%$ de confianza que la profundidad media poblacional remanente tras $50\,000\text{ millas}$ se encuentra comprendida entre $0.256\text{ pulgadas}$ y $0.384\text{ pulgadas}$.

		\begin{center}
			\includegraphics[width=0.65\textwidth]{pd3_assets/fig_p3.pdf}
		\end{center}
		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd3_assets/p3.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd3_assets/p3.txt}
	\end{solution}

	\question % Control de calidad de forjados — Población finita y factor corrector
	Para llevar a cabo un control de calidad sobre la resistencia a la rotura de los $N = 300$ forjados (suelos prefabricados) de una obra de construcción, se seleccionan aleatoriamente $n = 12$ forjados para pruebas de carga destructivas. El ensayo arrojó una resistencia media a la rotura de $\overline{x} = 350\text{ kg/cm}^2$ con una desviación estándar muestral de $s = 20\text{ kg/cm}^2$. Si se trabaja con un nivel de confianza del $90\%$:
	\begin{parts}
		\part ¿Ante qué tipo de muestreo nos encontramos y por qué debe emplearse el factor corrector de población finita?
		\part Suponiendo que la resistencia se distribuye normalmente, obtenga el intervalo de confianza para la resistencia media poblacional $\mu$.
	\end{parts}

	\begin{solution}
		\begin{parts}
			\part Los ensayos destructivos impiden la reposición de las unidades evaluadas, configurando un muestreo irrestricto sin reposición sobre una población finita de tamaño $N = 300$. Dado que la fracción de muestreo $f = n/N = 12/300 = 0.04$ es representativa y la extracción altera las probabilidades sucesivas, se introduce el factor corrector de población finita $\text{FPC} = \sqrt{\frac{N - n}{N - 1}} = \sqrt{\frac{288}{299}} \approx 0.98143$.

			\part Bajo normalidad con varianza desconocida, se emplea la distribución $t$ con $n - 1 = 11$ grados de libertad. Con un nivel de confianza del $90\%$ ($\alpha = 0.10$), el valor crítico es $t_{11, \; 0.95} = 1.7959$. Ajustando el error estándar por el FPC:
			\[
				E = t_{11, \; 0.95} \frac{s}{\sqrt{n}} \sqrt{\frac{N - n}{N - 1}} = 1.7959 \cdot \frac{20}{\sqrt{12}} \cdot 0.98143 \approx 10.176\text{ kg/cm}^2.
			\]
			De este modo, el intervalo de confianza es:
			\[
				\text{IC}_{0.90}(\mu) = [350 - 10.176, \; 350 + 10.176] = [339.824, \; 360.176]\text{ kg/cm}^2,
			\]
			estimándose con un $90\%$ de confianza que la resistencia media a la rotura de los $300$ forjados oscila entre $339.82\text{ kg/cm}^2$ y $360.18\text{ kg/cm}^2$.
		\end{parts}

		\begin{center}
			\includegraphics[width=0.65\textwidth]{pd3_assets/fig_p4.pdf}
		\end{center}
		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd3_assets/p4.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd3_assets/p4.txt}
	\end{solution}

	\question % Básculas de precisión (resueltos p.5) — Media con alta confianza
	Para calibrar el peso exacto de un patrón estándar en un laboratorio de metrología, se realizan $10$ pesadas independientes en básculas de precisión, obteniéndose las siguientes lecturas (en gramos):
	\[
		7.20, \quad 7.01, \quad 7.36, \quad 6.91, \quad 7.22, \quad 7.03, \quad 7.11, \quad 7.12, \quad 7.03, \quad 7.05.
	\]
	Asumiendo que las mediciones se distribuyen normalmente como $\mathcal{N}(\mu, \sigma^2)$, calcule un intervalo de confianza al nivel $\alpha = 0.001$ (confianza del $99.9\%$) para el peso exacto $\mu$.

	\begin{solution}
		A partir de las $n = 10$ observaciones se obtienen la media muestral $\overline{x} = \frac{71.04}{10} = 7.1040\text{ g}$ y la desviación estándar muestral $s = \sqrt{\frac{0.14884}{9}} \approx 0.1286\text{ g}$. Al no conocerse la varianza poblacional, el estadístico pivotal es $T \sim t_9$. Para un nivel de significancia $\alpha = 0.001$ (confianza $1 - \alpha = 0.999$), el cuantil crítico bilateral es $t_{9, \; 0.9995} = 4.7809$, determinando el margen de error:
		\[
			E = t_{9, \; 0.9995} \frac{s}{\sqrt{n}} = 4.7809 \cdot \frac{0.1286}{\sqrt{10}} \approx 0.1944\text{ g}.
		\]
		En consecuencia, el intervalo de confianza al $99.9\%$ es:
		\[
			\text{IC}_{0.999}(\mu) = [7.1040 - 0.1944, \; 7.1040 + 0.1944] = [6.9096, \; 7.2984]\text{ g},
		\]
		garantizando con un $99.9\%$ de confianza que el peso verdadero del patrón se encuentra entre $6.91\text{ g}$ y $7.30\text{ g}$.

		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd3_assets/p5.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd3_assets/p5.txt}
	\end{solution}

	% =========================================================================
	% BLOQUE 2: INTERVALOS DE CONFIANZA PARA LA PROPORCIÓN POBLACIONAL
	% =========================================================================

	\question % Encuesta de dietas y nutrición (Problema 6)
	En una encuesta poblacional diseñada para evaluar los hábitos alimenticios y la preocupación ciudadana por la salud, se consultó a una muestra aleatoria de $n = 965$ adultos si habían seguido alguna dieta nutricional específica en los últimos $5$ años. De los encuestados, $406$ respondieron afirmativamente. Con esta información:
	\begin{parts}
		\part Estime puntualmente la proporción poblacional $p$ de adultos que han seguido alguna dieta.
		\part Calcule el error típico (error estándar) del estimador anterior.
		\part Calcule e interprete un intervalo de confianza para $p$ con un nivel de confianza del $95\%$.
		\part Si para un estudio posterior se desea estimar $p$ con un margen de error máximo de $\pm 1\%$ y una confianza del $95\%$, ¿a cuántas personas se debe encuestar?
	\end{parts}

	\begin{solution}
		\begin{parts}
			\part La estimación puntual insesgada de máxima verosimilitud es la proporción muestral $\widehat{p} = \frac{406}{965} \approx 0.4207$ ($42.07\%$).

			\part El error estándar estimado del estimador es $\widehat{\text{SE}}(\widehat{p}) = \sqrt{\frac{\widehat{p}(1 - \widehat{p})}{n}} = \sqrt{\frac{0.4207 \cdot 0.5793}{965}} \approx 0.0159$.

			\part Dado que $n\widehat{p} = 406 \ge 10$ y $n(1 - \widehat{p}) = 559 \ge 10$, se aplica la aproximación normal asintótica de Wald con cuantil $z_{0.975} = 1.96$. El margen de error es $E = 1.96 \cdot 0.0159 \approx 0.0312$, configurando el intervalo de confianza:
			\[
				\text{IC}_{0.95}(p) = [0.4207 - 0.0312, \; 0.4207 + 0.0312] = [0.3895, \; 0.4519] \approx [0.39, \; 0.45],
			\]
			estimándose con un $95\%$ de confianza que entre el $39\%$ y el $45\%$ de la población ha seguido alguna dieta.

			\part Fijando un error máximo de $E = 0.01$ al $95\%$ de confianza ($z = 1.96$), el tamaño muestral requerido es:
			\[
				n = \frac{z^2 \widehat{p}(1 - \widehat{p})}{E^2} = \frac{(1.96)^2 \cdot 0.4207 \cdot 0.5793}{(0.01)^2} \approx 9362.5,
			\]
			siendo necesario encuestar a $9363$ personas para garantizar dicha precisión.
		\end{parts}

		\begin{center}
			\includegraphics[width=0.65\textwidth]{pd3_assets/fig_p6.pdf}
		\end{center}
		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd3_assets/p6.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd3_assets/p6.txt}
	\end{solution}

	\question % Lote de dispositivos fallados (Problema 11)
	Un fabricante de componentes electrónicos adquiere un gran lote de dispositivos usados y desea determinar la proporción $p$ de unidades defectuosas. Para ello, selecciona una muestra aleatoria de $n = 140$ componentes, encontrando que $35$ de ellos están defectuosos.
	\begin{parts}
		\part Calcule un intervalo de confianza del $99\%$ para la verdadera proporción poblacional $p$.
		\part ¿De qué tamaño deberá seleccionarse la muestra para que la proporción muestral no difiera de la proporción poblacional en más de $0.03$ con un nivel de confianza del $95\%$?
	\end{parts}

	\begin{solution}
		\begin{parts}
			\part La proporción muestral observada es $\widehat{p} = \frac{35}{140} = 0.25$. Para un nivel de confianza del $99\%$ ($\alpha = 0.01$), el cuantil normal bilateral es $z_{0.995} = 2.5758$. El error estándar es $\widehat{\text{SE}}(\widehat{p}) = \sqrt{\frac{0.25 \cdot 0.75}{140}} \approx 0.03660$, con lo cual el margen de error resulta $E = 2.5758 \cdot 0.03660 \approx 0.0943$. De este modo:
			\[
				\text{IC}_{0.99}(p) = [0.25 - 0.0943, \; 0.25 + 0.0943] = [0.1557, \; 0.3443],
			\]
			estimándose con un $99\%$ de confianza que la proporción de unidades defectuosas se ubica entre el $15.57\%$ y el $34.43\%$.

			\part Con una tolerancia de $E = 0.03$ al $95\%$ de confianza ($z = 1.96$), el tamaño muestral necesario es:
			\[
				n = \frac{z^2 \widehat{p}(1 - \widehat{p})}{E^2} = \frac{(1.96)^2 \cdot 0.25 \cdot 0.75}{(0.03)^2} = \frac{3.8416 \cdot 0.1875}{0.0009} \approx 800.33,
			\]
			requiriéndose una muestra mínima de $801$ dispositivos.
		\end{parts}

		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd3_assets/p7.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd3_assets/p7.txt}
	\end{solution}

	\question % Comparación metodológica de dos muestreos para proporción (Problema 5)
	Para estimar la proporción $p$ de familias con ingresos anuales superiores a $80\,000\text{ euros}$ en una región, dos equipos de estadística realizan dos diseños de muestreo distintos bajo las mismas condiciones: idéntico tamaño de muestra $n$, muestreo aleatorio simple e idéntico nivel de confianza del $95.5\%$ ($z = 2$).
	\begin{itemize}
		\item En la ficha técnica del \textbf{Muestreo A}, al no disponerse de estudios previos, se asume el escenario conservador $p = q = 0.5$.
		\item En la ficha técnica del \textbf{Muestreo B}, se utiliza como estimador preliminar la proporción $\widehat{p}_{\text{piloto}}$ obtenida en un sondeo anterior, donde se registró que $\widehat{p}_{\text{piloto}} < 0.5$.
	\end{itemize}
	Responda fundamentando matemáticamente: ¿Cuál de los dos muestreos proporcionará un intervalo de confianza de menor amplitud? ¿Por qué? ¿Cuál de los dos enfoques es más riguroso y eficiente desde la perspectiva de la teoría de estimación?

	\begin{solution}
		La amplitud del intervalo de Wald es $L(p) = 2z \sqrt{\frac{p(1 - p)}{n}}$. La función de variabilidad $g(p) = p(1 - p) = p - p^2$ es estrictamente cóncava ($g''(p) = -2 < 0$) y alcanza su máximo absoluto único en $p = 0.5$, donde $g(0.5) = 0.25$. Para cualquier valor preliminar $\widehat{p}_{\text{piloto}} \neq 0.5$, se cumple estrictamente $\widehat{p}_{\text{piloto}}(1 - \widehat{p}_{\text{piloto}}) < 0.25$, de modo que:
		\[
			L_B = 2z \sqrt{\frac{\widehat{p}_{\text{piloto}}(1 - \widehat{p}_{\text{piloto}})}{n}} < 2z \sqrt{\frac{0.25}{n}} = L_A.
		\]
		Por ende, el Muestreo B produce un intervalo de menor amplitud. Metodológicamente es el diseño más riguroso y eficiente porque incorpora información muestral a priori válida, evitando la sobrestimación del error estándar inherente al escenario pesimista de ignorancia total $p = 0.5$.

		\begin{center}
			\includegraphics[width=0.65\textwidth]{pd3_assets/fig_p8.pdf}
		\end{center}
		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd3_assets/p8.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd3_assets/p8.txt}
	\end{solution}

	\question % Recién nacidos varones (resueltos p.5)
	En un estudio demográfico llevado a cabo en un hospital materno-infantil, se registró el sexo de $n = 123$ nacimientos consecutivos, encontrándose que $67$ de los recién nacidos fueron varones.
	Calcule un intervalo de confianza al nivel $\alpha = 0.05$ (confianza del $95\%$) para la probabilidad $p$ de que un recién nacido en dicha población sea varón.

	\begin{solution}
		A partir de $x = 67$ éxitos en $n = 123$ ensayos, la proporción observada es $\widehat{p} = \frac{67}{123} \approx 0.5447$. Verificándose que $n\widehat{p} \ge 5$ y $n(1 - \widehat{p}) \ge 5$, el error estándar asintótico es $\widehat{\text{SE}} = \sqrt{\frac{0.5447 \cdot 0.4553}{123}} \approx 0.0449$. Con $z_{0.975} = 1.96$, el margen de error es $E = 1.96 \cdot 0.0449 \approx 0.0880$, obteniéndose:
		\[
			\text{IC}_{0.95}(p) = [0.5447 - 0.0880, \; 0.5447 + 0.0880] = [0.4567, \; 0.6327].
		\]
		Con un $95\%$ de confianza, la verdadera proporción de recién nacidos varones oscila entre el $45.67\%$ y el $63.27\%$, siendo plenamente compatible con el promedio biológico estándar ($p \approx 0.51$).

		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd3_assets/p9.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd3_assets/p9.txt}
	\end{solution}

	% =========================================================================
	% BLOQUE 3: INTERVALOS DE CONFIANZA PARA LA VARIANZA Y COCIENTE DE VARIANZAS
	% =========================================================================

	\question % Uniformidad de llenado detergente (Problema 9) — Varianza Chi-cuadrado
	Un fabricante de detergente líquido está interesado en la uniformidad de una máquina automatizada de embotellado. Específicamente, los estándares de calidad exigen que la desviación estándar poblacional $\sigma$ del proceso de llenado no supere las $0.15\text{ onzas líquidas}$; en caso contrario, se generaría una proporción inaceptable de botellas con contenido insuficiente.
	Asumiendo que el volumen de llenado se distribuye normalmente, se tomó una muestra aleatoria de $n = 20$ botellas, obteniéndose una cuasivarianza muestral de $s^2 = 0.0153\text{ oz}^2$.
	\begin{parts}
		\part Calcule un intervalo de confianza del $95\%$ para la verdadera varianza poblacional $\sigma^2$ del proceso.
		\part A partir del resultado anterior, obtenga el intervalo de confianza para la desviación estándar $\sigma$ y determine si la máquina cumple con la especificación de calidad al nivel del $95\%$.
	\end{parts}

	\begin{solution}
		\begin{parts}
			\part Bajo normalidad, el estadístico pivotal para la varianza es $Q = \frac{(n - 1)S^2}{\sigma^2} \sim \chi_{n-1}^2 = \chi_{19}^2$. Para un nivel de confianza del $95\%$ ($\alpha = 0.05$), los cuantiles Chi-cuadrado con $19$ grados de libertad son $\chi_{19, \; 0.025}^2 = 8.9065$ y $\chi_{19, \; 0.975}^2 = 32.8523$. Despejando $\sigma^2$ con $(n - 1)s^2 = 19 \cdot 0.0153 = 0.2907$:
			\[
				\text{IC}_{0.95}(\sigma^2) = \left[ \frac{0.2907}{32.8523}, \; \frac{0.2907}{8.9065} \right] = [0.00885, \; 0.03264]\text{ oz}^2.
			\]

			\part Extrayendo la raíz cuadrada término a término:
			\[
				\text{IC}_{0.95}(\sigma) = \left[ \sqrt{0.00885}, \; \sqrt{0.03264} \right] = [0.0941, \; 0.1807]\text{ oz}.
			\]
			Puesto que el límite superior ($0.1807\text{ oz}$) excede el umbral de tolerancia de $0.15\text{ oz}$, no se puede garantizar con un $95\%$ de confianza el cumplimiento de la norma de calidad; el equipo requiere ajuste en el dosificador.
		\end{parts}

		\begin{center}
			\includegraphics[width=0.65\textwidth]{pd3_assets/fig_p10.pdf}
		\end{center}
		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd3_assets/p10.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd3_assets/p10.txt}
	\end{solution}

	\question % Proceso de fabricación con media conocida mu=0 (resueltos p.6)
	En un proceso de torneado de precisión, el error de desviación radial respecto al centro teórico nominal sigue una distribución normal $\mathcal{N}(\mu, \sigma^2)$ con media conocida $\mu = 0\text{ mm}$. A partir de una muestra de $n = 9$ piezas seleccionadas en la línea de montaje, se registraron las siguientes desviaciones:
	\[
		1.2, \quad -2.2, \quad -3.1, \quad -0.2, \quad 0.5, \quad 0.6, \quad -2.1, \quad 2.2, \quad 1.3.
	\]
	Deduzca el estadístico pivotal apropiado aprovechando el conocimiento de $\mu = 0$ y determine un intervalo de confianza al nivel $\alpha = 0.05$ ($95\%$ de confianza) para la varianza $\sigma^2$.

	\begin{solution}
		Dado que $\mu = 0$ es conocida, las variables estandarizadas $\frac{X_i}{\sigma} \sim \mathcal{N}(0, 1)$ permiten construir la suma de cuadrados completa sin estimar la media, conservando $n = 9$ grados de libertad: $Q = \sum_{i=1}^9 \left(\frac{X_i}{\sigma}\right)^2 = \frac{\sum X_i^2}{\sigma^2} \sim \chi_9^2$. La suma observada es $\sum_{i=1}^9 x_i^2 = 27.48$. Para un nivel de confianza del $95\%$, los cuantiles son $\chi_{9, \; 0.025}^2 = 2.7004$ y $\chi_{9, \; 0.975}^2 = 19.0228$. El intervalo para $\sigma^2$ es:
		\[
			\text{IC}_{0.95}(\sigma^2) = \left[ \frac{27.48}{19.0228}, \; \frac{27.48}{2.7004} \right] = [1.4446, \; 10.1763]\text{ mm}^2,
		\]
		concluyéndose con un $95\%$ de confianza que la verdadera varianza del proceso se ubica entre $1.44\text{ mm}^2$ y $10.18\text{ mm}^2$.

		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd3_assets/p11.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd3_assets/p11.txt}
	\end{solution}

	\question % Cromatógrafo y precisión analítica (resueltos p.9)
	Un laboratorio químico sospecha que un cromatógrafo de gases ha perdido precisión analítica. Para verificarlo, se realizan $8$ mediciones independientes sobre una muestra patrón de referencia certificada al $90\%$, obteniendo los siguientes porcentajes:
	\[
		93.3, \quad 86.8, \quad 90.4, \quad 90.1, \quad 94.9, \quad 91.6, \quad 92.3, \quad 96.5.
	\]
	Asumiendo normalidad en los errores analíticos, construya un intervalo de confianza al nivel del $95\%$ para la varianza $\sigma^2$ y la desviación estándar $\sigma$. ¿Es aceptable la precisión del instrumento?

	\begin{solution}
		Para $n = 8$, la varianza muestral calculada es $s^2 = \frac{59.8888}{7} \approx 8.5555$, correspondiente a una desviación de $s \approx 2.9250\%$. El estadístico pivotal es $\chi_7^2$. Con un $95\%$ de confianza, los cuantiles son $\chi_{7, \; 0.025}^2 = 1.6899$ y $\chi_{7, \; 0.975}^2 = 16.0128$. Por ende:
		\[
			\text{IC}_{0.95}(\sigma^2) = \left[ \frac{7 \cdot 8.5555}{16.0128}, \; \frac{7 \cdot 8.5555}{1.6899} \right] = [3.7401, \; 35.4393].
		\]
		Extrayendo raíces cuadradas, el intervalo para la desviación estándar es $\text{IC}_{0.95}(\sigma) = [1.9339, \; 5.9531]\%$. Una dispersión de hasta casi $6\%$ en una solución patrón certificada refleja una variabilidad excesiva, confirmando que la precisión del cromatógrafo es insuficiente.

		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd3_assets/p12.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd3_assets/p12.txt}
	\end{solution}

	\question % Rugosidad titanio — Cociente de varianzas F-Snedecor (Problema 10)
	Una compañía aeronáutica fabrica álabes para turbinas en una aleación de titanio. La operación de terminado incluye un proceso de esmerilado superficial. Se dispone de dos procesos alternativos (Proceso 1 y Proceso 2) que producen la misma rugosidad superficial promedio. Con el objetivo de seleccionar el proceso con menor variabilidad, se toman muestras aleatorias independientes:
	\begin{itemize}
		\item Proceso 1: $n_1 = 12$ piezas con desviación estándar muestral $s_1 = 5.1\text{ micropulgadas}$.
		\item Proceso 2: $n_2 = 15$ piezas con desviación estándar muestral $s_2 = 4.7\text{ micropulgadas}$.
	\end{itemize}
	Asumiendo que la rugosidad en ambos procesos sigue distribuciones normales independientes, halle un intervalo de confianza al $90\%$ para el cociente de varianzas $\frac{\sigma_1^2}{\sigma_2^2}$. ¿Puede afirmarse que alguno de los dos procesos presenta una variabilidad significativamente menor?

	\begin{solution}
		El cociente muestral de varianzas es $\frac{s_1^2}{s_2^2} = \frac{(5.1)^2}{(4.7)^2} = \frac{26.01}{22.09} \approx 1.1775$. El estadístico pivotal bajo normalidad e independencia es $F = \frac{S_1^2/\sigma_1^2}{S_2^2/\sigma_2^2} \sim \mathcal{F}_{11, 14}$. Para un nivel de confianza del $90\%$ ($\alpha = 0.10$), los cuantiles críticos son $F_{11, 14, \; 0.95} \approx 2.5655$ y $F_{14, 11, \; 0.95} \approx 2.7386$. Despejando $\frac{\sigma_1^2}{\sigma_2^2}$:
		\[
			\text{IC}_{0.90}\left(\frac{\sigma_1^2}{\sigma_2^2}\right) = \left[ \frac{1.1775}{2.5655}, \; 1.1775 \cdot 2.7386 \right] = [0.4590, \; 3.2246].
		\]
		Puesto que el valor $1$ está contenido en el intervalo ($0.4590 \le 1 \le 3.2246$), no se cuenta con evidencia estadística para afirmar que la variabilidad de ambos procesos de esmerilado sea diferente.

		\begin{center}
			\includegraphics[width=0.65\textwidth]{pd3_assets/fig_p13.pdf}
		\end{center}
		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd3_assets/p13.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd3_assets/p13.txt}
	\end{solution}

	% =========================================================================
	% BLOQUE 4: INTERVALOS DE CONFIANZA PARA LA DIFERENCIA DE MEDIAS
	% =========================================================================

	\question % FEV1 Medicamentos pareados (Problema 7) — Muestras dependientes
	Se desea comparar el efecto broncodilatador de un nuevo fármaco $X$ frente a un medicamento estándar $Y$ en pacientes con insuficiencia respiratoria. Se seleccionaron $n = 14$ pacientes a los que se administraron ambos tratamientos en períodos consecutivos de un mes de manera cruzada y aleatorizada. En la cuarta semana de cada fármaco se midió el volumen espiratorio forzado en un segundo ($\text{FEV}_1$, en litros), obteniéndose las siguientes diferencias individuales $D_i = X_i - Y_i$:
	\begin{center}
	\begin{tabular}{lcccccccccccccc}
		\hline
		\textbf{Paciente} & 1 & 2 & 3 & 4 & 5 & 6 & 7 & 8 & 9 & 10 & 11 & 12 & 13 & 14 \\
		\hline
		$X_i$ & 2.9 & 4.0 & 3.4 & 3.2 & 3.8 & 5.2 & 3.9 & 3.9 & 2.5 & 6.5 & 5.5 & 4.0 & 5.3 & 4.3 \\
		$Y_i$ & 3.9 & 3.9 & 3.3 & 4.3 & 3.2 & 3.5 & 2.7 & 2.4 & 3.6 & 2.1 & 4.0 & 3.9 & 4.0 & 2.3 \\
		$D_i = X_i - Y_i$ & -1.0 & 0.1 & 0.1 & -1.1 & 0.6 & 1.7 & 1.2 & 1.5 & -1.1 & 4.4 & 1.5 & 0.1 & 1.3 & 2.0 \\
		\hline
	\end{tabular}
	\end{center}
	Asumiendo normalidad en las diferencias, determine un intervalo de confianza al $90\%$ para la diferencia media poblacional de capacidad espiratoria $\mu_D = \mu_X - \mu_Y$. ¿Demuestra el nuevo fármaco una mejora significativa?

	\begin{solution}
		Al provenir los datos del mismo grupo de pacientes en un diseño cruzado, las muestras son pareadas y se analiza la variable $D = X - Y$. Para las $n = 14$ diferencias, la media muestral es $\overline{d} = \frac{11.3}{14} \approx 0.8071\text{ L}$ y la desviación estándar muestral es $s_D \approx 1.4824\text{ L}$. El estadístico pivotal sigue una distribución $t_{13}$ con cuantil crítico bilateral $t_{13, \; 0.95} = 1.7709$ al nivel del $90\%$. El margen de error es $E = 1.7709 \cdot \frac{1.4824}{\sqrt{14}} \approx 0.7016\text{ L}$, produciendo el intervalo:
		\[
			\text{IC}_{0.90}(\mu_D) = [0.8071 - 0.7016, \; 0.8071 + 0.7016] = [0.1055, \; 1.5088]\text{ L}.
		\]
		Como el intervalo se encuentra estrictamente en la región positiva y no incluye el cero ($0 \notin [0.11, 1.51]$), se concluye con un $90\%$ de confianza que el nuevo fármaco genera una mejora broncodilatadora estadísticamente significativa en comparación con el tratamiento estándar.

		\begin{center}
			\includegraphics[width=0.65\textwidth]{pd3_assets/fig_p14.pdf}
		\end{center}
		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd3_assets/p14.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd3_assets/p14.txt}
	\end{solution}

	\question % Motores A y B (Problema 13) — Varianzas poblacionales conocidas
	En un estudio comparativo de eficiencia energética automotriz, se contrastó el rendimiento de combustible (en millas por galón, mpg) de dos motores, tipo A y tipo B, bajo idénticas condiciones de laboratorio:
	\begin{itemize}
		\item Motor A: $n_A = 50$ pruebas, media muestral $\overline{x}_A = 36\text{ mpg}$ y desviación estándar poblacional conocida $\sigma_A = 6\text{ mpg}$.
		\item Motor B: $n_B = 75$ pruebas, media muestral $\overline{x}_B = 42\text{ mpg}$ y desviación estándar poblacional conocida $\sigma_B = 8\text{ mpg}$.
	\end{itemize}
	Calcule un intervalo de confianza del $96\%$ para la diferencia de medias poblacionales $\mu_B - \mu_A$.

	\begin{solution}
		Para muestras independientes con varianzas poblacionales conocidas $\sigma_A^2 = 36$ y $\sigma_B^2 = 64$, la diferencia de medias muestrales es $\overline{x}_B - \overline{x}_A = 42 - 36 = 6\text{ mpg}$. El error estándar exacto es $\text{SE} = \sqrt{\frac{36}{50} + \frac{64}{75}} = \sqrt{0.72 + 0.8533} \approx 1.2543\text{ mpg}$. Para un nivel de confianza del $96\%$ ($\alpha = 0.04$), el valor crítico normal bilateral es $z_{0.98} \approx 2.0537$, arrojando un margen de error $E = 2.0537 \cdot 1.2543 \approx 2.5761\text{ mpg}$. Así:
		\[
			\text{IC}_{0.96}(\mu_B - \mu_A) = [6 - 2.5761, \; 6 + 2.5761] = [3.4239, \; 8.5761]\text{ mpg},
		\]
		estimándose con un $96\%$ de certeza que el motor tipo B ofrece en promedio entre $3.42$ y $8.58\text{ mpg}$ más de rendimiento que el motor tipo A.

		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd3_assets/p15.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd3_assets/p15.txt}
	\end{solution}

	\question % Control de calidad semanal (resueltos p.10) — Varianzas iguales desconocidas (Pooled)
	En el departamento de control de calidad de una planta metalmecánica se desea determinar si se produjo un descenso en la calidad media de la producción entre dos semanas consecutivas (Semana 1 y Semana 2) tras una avería registrada durante el fin de semana. La calidad se mide en una escala de $0$ a $100$ puntos en muestras independientes de $8$ artículos por semana:
	\begin{align*}
		\text{Semana 1: } & 93, \; 86, \; 90, \; 90, \; 94, \; 91, \; 92, \; 96 \\
		\text{Semana 2: } & 93, \; 87, \; 97, \; 90, \; 88, \; 87, \; 84, \; 93
	\end{align*}
	Suponiendo que las puntuaciones se distribuyen normalmente con varianzas poblacionales iguales ($\sigma_1^2 = \sigma_2^2$), construya un intervalo de confianza del $95\%$ para la diferencia de medias $\mu_1 - \mu_2$. ¿Hubo un descenso significativo de la calidad?

	\begin{solution}
		Para $n_1 = n_2 = 8$, las medias y varianzas muestrales son $\overline{x}_1 = 91.50$, $s_1^2 \approx 9.1429$ y $\overline{x}_2 = 89.875$, $s_2^2 \approx 17.8393$. La varianza combinada ponderada con $n_1 + n_2 - 2 = 14$ grados de libertad es $s_p^2 = \frac{7(9.1429) + 7(17.8393)}{14} \approx 13.4911$, lo que da $s_p \approx 3.6730$. Con $t_{14, \; 0.975} = 2.1448$, el margen de error es $E = 2.1448 \cdot 3.6730 \cdot \sqrt{\frac{1}{8} + \frac{1}{8}} \approx 3.9389$. Por tanto:
		\[
			\text{IC}_{0.95}(\mu_1 - \mu_2) = [1.625 - 3.9389, \; 1.625 + 3.9389] = [-2.3139, \; 5.5639].
		\]
		Al incluir el cero, no existe evidencia estadística de un descenso significativo en la calidad media entre ambas semanas.

		\begin{center}
			\includegraphics[width=0.65\textwidth]{pd3_assets/fig_p16.pdf}
		\end{center}
		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd3_assets/p16.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd3_assets/p16.txt}
	\end{solution}

	% =========================================================================
	% BLOQUE 5: OTRAS ESTIMACIONES POR INTERVALO Y TAMAÑOS MUESTRALES
	% =========================================================================

	\question % Caries en niños — Diferencia de proporciones (Problema 8)
	Se llevó a cabo una investigación epidemiológica para evaluar la efectividad de un plan de odontología preventiva contra la caries en niños de edad escolar. Se conformaron dos grupos independientes: un grupo de control (niños que no siguieron el plan) y un grupo de prevención (niños incorporados al plan). Los resultados observados fueron:
	\begin{center}
	\begin{tabular}{lccc}
		\hline
		\textbf{Grupo} & \textbf{Con caries} & \textbf{Sin caries} & \textbf{Total evaluados} \\
		\hline
		Grupo Control & $10$ & $26$ & $n_1 = 36$ \\
		Grupo Prevención & $6$ & $32$ & $n_2 = 38$ \\
		\hline
	\end{tabular}
	\end{center}
	Calcule un intervalo de confianza del $95\%$ para la diferencia entre la proporción de caries del grupo control y la del grupo de prevención ($p_1 - p_2$). Interprete el resultado.

	\begin{solution}
		Las proporciones muestrales son $\widehat{p}_1 = \frac{10}{36} \approx 0.2778$ y $\widehat{p}_2 = \frac{6}{38} \approx 0.1579$, con diferencia $\widehat{p}_1 - \widehat{p}_2 \approx 0.1199$. El error estándar de la diferencia es $\widehat{\text{SE}} = \sqrt{\frac{0.2778(0.7222)}{36} + \frac{0.1579(0.8421)}{38}} \approx 0.0952$. Al $95\%$ de confianza ($z = 1.96$), el margen de error es $E = 1.96 \cdot 0.0952 \approx 0.1867$, obteniéndose:
		\[
			\text{IC}_{0.95}(p_1 - p_2) = [0.1199 - 0.1867, \; 0.1199 + 0.1867] = [-0.0668, \; 0.3066].
		\]
		Dado que el intervalo contiene el valor cero, la muestra no evidencia una diferencia concluyente entre ambos grupos al nivel del $95\%$.

		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd3_assets/p17.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd3_assets/p17.txt}
	\end{solution}

	\question % Vacuna contra la gripe — Diferencia de proporciones con muestras grandes (Problema 12)
	En un ensayo clínico a gran escala para evaluar la eficacia de una nueva vacuna profiláctica contra la influenza, se administró el biológico a una muestra aleatoria de $n_1 = 3000$ sujetos, de los cuales únicamente $13$ contrajeron la gripe. En paralelo, un grupo de control no vacunado compuesto por $n_2 = 2500$ sujetos seleccionados al azar registró $170$ personas contagiadas.
	Construya un intervalo de confianza al nivel del $95\%$ para la diferencia entre la proporción de contagios en el grupo vacunado y el no vacunado ($p_{\text{vac}} - p_{\text{ctrl}}$). Interprete el impacto epidemiológico del resultado.

	\begin{solution}
		Las proporciones de contagio son $\widehat{p}_1 = \frac{13}{3000} \approx 0.004333$ y $\widehat{p}_2 = \frac{170}{2500} = 0.068000$, arrojando una diferencia muestral de $\widehat{p}_1 - \widehat{p}_2 \approx -0.063667$. El error estándar con muestras grandes es $\widehat{\text{SE}} \approx 0.005176$, y el margen de error al $95\%$ es $E = 1.96 \cdot 0.005176 \approx 0.010144$. El intervalo de confianza es:
		\[
			\text{IC}_{0.95}(p_{\text{vac}} - p_{\text{ctrl}}) = [-0.06367 - 0.01014, \; -0.06367 + 0.01014] = [-0.0738, \; -0.0535],
		\]
		situándose enteramente en valores negativos y demostrando que la vacuna reduce la incidencia de contagio entre $5.35\%$ y $7.38\%$ de forma altamente significativa.

		\begin{center}
			\includegraphics[width=0.65\textwidth]{pd3_assets/fig_p18.pdf}
		\end{center}
		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd3_assets/p18.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd3_assets/p18.txt}
	\end{solution}

	\question % Determinación de tamaño muestral para proporción con lote de piezas (resueltos p.11)
	El jefe de control de recepción de una planta de ensamblaje recibe un lote de $N = 2000$ piezas metálicas. El fabricante sostiene que en el lote no hay más de un $5\%$ de piezas defectuosas ($p \le 0.05$).
	\begin{parts}
		\part ¿Cuántas piezas se deben inspeccionar para estimar la proporción poblacional de defectuosos con un margen de error no mayor a $E = 0.05$ y una confianza del $95\%$, si se toma como referencia la cota máxima informada por el proveedor ($p = 0.05$)?
		\part ¿Cuál sería el tamaño de muestra requerido si no se dispusiera de ninguna información a priori sobre la calidad del lote?
		\part Si se toma una muestra de $n = 100$ artículos y se encuentran $4$ defectuosos, construya un intervalo de confianza al $95\%$ para la proporción del lote. ¿Debe aceptarse la aseveración del fabricante?
	\end{parts}

	\begin{solution}
		\begin{parts}
			\part Con $p = 0.05$, $E = 0.05$ y $z = 1.96$, el tamaño base sin reposición es $n_0 = \frac{(1.96)^2 (0.05)(0.95)}{(0.05)^2} \approx 72.99$. Ajustando por población finita $N = 2000$: $n = \frac{73}{1 + 72/2000} \approx 70.46 \implies 71\text{ piezas}$.

			\part Sin información previa se asume el escenario conservador $p = 0.5$, donde $n_0 = \frac{(1.96)^2 (0.25)}{(0.05)^2} \approx 384.16$. Ajustando por $N = 2000$: $n = \frac{384.16}{1 + 383.16/2000} \approx 322.4 \implies 323\text{ piezas}$.

			\part Para $n = 100$ con $x = 4$, $\widehat{p} = 0.04$. Con el factor corrector FPC, el error estándar es $\widehat{\text{SE}} = \sqrt{\frac{0.04(0.96)}{100}} \sqrt{\frac{1900}{1999}} \approx 0.0191$, dando un margen de error $E = 1.96 \cdot 0.0191 \approx 0.0374$. El intervalo resultante es $\text{IC}_{0.95}(p) = [0.0026, \; 0.0774]$. Como el límite incluye el $5\%$, la aseveración del proveedor es admisible.
		\end{parts}

		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd3_assets/p19.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd3_assets/p19.txt}
	\end{solution}

	\question % Determinación de tamaño muestral para la media (resueltos p.6)
	En un experimento de laboratorio de física nuclear se busca medir con extrema exactitud la vida media $\mu$ de una partícula inestable. Se sabe por mediciones históricas que la dispersión de las lecturas sigue una distribución normal $\mathcal{N}(\mu, \sigma^2)$ con desviación estándar conocida $\sigma = 3\text{ picosegundos}$.
	\begin{parts}
		\part Calcule el tamaño de muestra $n$ que debe registrarse para garantizar que la media muestral $\overline{X}$ no difiera de $\mu$ en más de $0.001\text{ picosegundos}$ con un nivel de confianza del $95\%$.
		\part Explique cómo se ve afectado el tamaño muestral si se exige duplicar la precisión (reducir el error a la mitad, $E = 0.0005\text{ ps}$) manteniendo el mismo nivel de confianza.
	\end{parts}

	\begin{solution}
		\begin{parts}
			\part Para un error $E = 0.001\text{ ps}$ con $\sigma = 3\text{ ps}$ y $z_{0.975} = 1.96$, el tamaño muestral es:
			\[
				n = \left(\frac{z \sigma}{E}\right)^2 = \left(\frac{1.96 \cdot 3}{0.001}\right)^2 = (5880)^2 = 34\,574\,400 \approx 34.57\text{ millones de lecturas}.
			\]

			\part Como $n \propto \frac{1}{E^2}$, reducir el error a la mitad ($E' = E/2$) implica $n' = \left(\frac{z \sigma}{E/2}\right)^2 = 4 \left(\frac{z \sigma}{E}\right)^2 = 4n$. Duplicar la precisión exige cuadruplicar el tamaño de muestra, requiriendo aproximadamente $138.3$ millones de observaciones.
		\end{parts}

		\begin{center}
			\includegraphics[width=0.65\textwidth]{pd3_assets/fig_p20.pdf}
		\end{center}
		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd3_assets/p20.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd3_assets/p20.txt}
	\end{solution}

\end{questions}

\vfill
\begin{flushright}\bfseries
	Lima, 12 de octubre de 2026
\end{flushright}

\end{document}
"""

with open("/home/carlosal1015/Documents/finite-volume-hyperbolic-problems/inferential/2026-2/others/pd3.tex", "w", encoding="utf-8") as f:
    f.write(header)

print("pd3.tex reescrito con minted y redacción compacta.")
