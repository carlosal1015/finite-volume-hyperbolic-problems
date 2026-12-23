"""Generador del archivo pd3.tex con 20 preguntas categorizadas y soluciones detalladas."""

import os

content = r"""% arara: clean: {
% arara: --> extensions:
% arara: --> ['aux', 'log', 'out', 'pdf']
% arara: --> }
% arara: lualatex: {
% arara: --> shell: no,
% arara: --> draft: yes,
% arara: --> interaction: batchmode
% arara: --> }
% arara: lualatex: {
% arara: --> shell: no,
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
		\textbf{Identificación del modelo estadístico:}
		Sea $X$ la variable aleatoria que denota la altura preferida del teclado (en cm). Se asume $X \sim \mathcal{N}(\mu, \sigma^2)$ con desviación estándar conocida $\sigma = 2\text{ cm}$ y tamaño muestral $n = 31$. La media muestral observada es $\overline{x} = 80\text{ cm}$.

		\textbf{Estadístico pivotal:}
		Como la varianza poblacional $\sigma^2$ es conocida, el estadístico pivotal para $\mu$ es la normal estándar:
		\[
			Z = \frac{\overline{X} - \mu}{\sigma / \sqrt{n}} \sim \mathcal{N}(0, 1).
		\]
		Para un nivel de confianza del $1 - \alpha = 0.95$, tenemos $\alpha = 0.05$ y $\alpha/2 = 0.025$. El valor crítico satisface $z_{1 - \alpha/2} = z_{0.975} = 1.96$.

		\textbf{Cálculo del margen de error e intervalo:}
		El margen de error viene dado por:
		\[
			E = z_{1 - \alpha/2} \frac{\sigma}{\sqrt{n}} = 1.96 \cdot \frac{2}{\sqrt{31}} \approx 1.96 \cdot \frac{2}{5.5678} \approx 0.7040\text{ cm}.
		\]
		Por consiguiente, los extremos del intervalo de confianza son:
		\begin{align*}
			\text{IC}_{0.95}(\mu) &= \left[ \overline{x} - z_{0.975} \frac{\sigma}{\sqrt{n}}, \; \overline{x} + z_{0.975} \frac{\sigma}{\sqrt{n}} \right] \\
			&= \left[ 80 - 0.7040, \; 80 + 0.7040 \right] \\
			&= [79.2960, \; 80.7040]\text{ cm}.
		\end{align*}
		\textbf{Interpretación:} Con un nivel de confianza del $95\%$, se estima que la verdadera altura promedio preferida del teclado por los mecanógrafos se encuentra entre $79.30\text{ cm}$ y $80.70\text{ cm}$.
	\end{solution}

	\question % Devore (2008) — Voltaje de ruptura (Muestra grande, varianza desconocida)
	El voltaje de ruptura de corriente alterna de un líquido aislante indica su rigidez dieléctrica. Una muestra aleatoria de $n = 48$ observaciones de voltaje de ruptura de un circuito particular en condiciones controladas entregó un promedio muestral de $\overline{x} = 54.7\text{ kV}$ y una desviación estándar muestral de $s = 5.23\text{ kV}$. Obtenga un intervalo de confianza con un nivel del $95\%$ para la media poblacional $\mu$ del voltaje de ruptura.

	\begin{solution}
		\textbf{Identificación del modelo estadístico:}
		La variable de interés $X$ es el voltaje de ruptura en kilovoltios. No se conoce la distribución exacta de la población ni la desviación estándar poblacional $\sigma$. Sin embargo, dado que el tamaño muestral $n = 48 > 30$ es suficientemente grande, por el Teorema del Límite Central (TLC) y el Teorema de Slutsky, la distribución de la media muestral estandarizada converge a una normal estándar.

		\textbf{Estadístico pivotal asintótico:}
		\[
			Z \approx \frac{\overline{X} - \mu}{S / \sqrt{n}} \xrightarrow{d} \mathcal{N}(0, 1).
		\]
		Para un nivel de confianza del $95\%$ ($\alpha = 0.05$), el cuantil correspondiente es $z_{0.975} = 1.96$.

		\textbf{Cálculo del error estándar y del intervalo:}
		El error estándar de la media es:
		\[
			\widehat{\text{SE}}(\overline{X}) = \frac{s}{\sqrt{n}} = \frac{5.23}{\sqrt{48}} \approx \frac{5.23}{6.9282} \approx 0.7549\text{ kV}.
		\]
		El margen de error es:
		\[
			E = z_{0.975} \frac{s}{\sqrt{n}} = 1.96 \cdot 0.7549 \approx 1.4796\text{ kV}.
		\]
		Por lo tanto, el intervalo de confianza al $95\%$ es:
		\begin{align*}
			\text{IC}_{0.95}(\mu) &= \left[ \overline{x} - 1.4796, \; \overline{x} + 1.4796 \right] \\
			&= \left[ 54.7 - 1.4796, \; 54.7 + 1.4796 \right] \\
			&= [53.2204, \; 56.1796]\text{ kV}.
		\end{align*}
		\textbf{Interpretación:} Se tiene un $95\%$ de confianza en que el voltaje medio de ruptura del dieléctrico bajo estas condiciones se encuentra entre $53.22\text{ kV}$ y $56.18\text{ kV}$.
	\end{solution}

	\question % Lind et al. (2012) — Desgaste de llantas (Muestra pequeña, varianza desconocida, t-Student)
	Un fabricante de llantas desea investigar la durabilidad y seguridad de su producto insignia. Una muestra aleatoria de $n = 10$ neumáticos sometidos a un recorrido de prueba de $50\,000\text{ millas}$ reveló una media muestral de $\overline{x} = 0.32\text{ pulgadas}$ de dibujo (cuerda restante) con una desviación estándar muestral de $s = 0.09\text{ pulgadas}$. Sabiendo que la durabilidad se distribuye normalmente, construya un intervalo de confianza del $95\%$ para la media poblacional $\mu$.

	\begin{solution}
		\textbf{Identificación del modelo estadístico:}
		Sea $X$ la profundidad de cuerda restante en pulgadas tras $50\,000\text{ millas}$. Se asume que $X \sim \mathcal{N}(\mu, \sigma^2)$ con $\sigma^2$ desconocida y un tamaño muestral pequeño $n = 10 < 30$. Los datos muestrales son $\overline{x} = 0.32$ y $s = 0.09$.

		\textbf{Estadístico pivotal exacto:}
		Bajo el supuesto de normalidad estricta y varianza desconocida, el estadístico apropiado es la distribución $t$ de Student con $n - 1$ grados de libertad:
		\[
			T = \frac{\overline{X} - \mu}{S / \sqrt{n}} \sim t_{n-1} = t_9.
		\]
		Para un nivel de confianza del $95\%$ ($\alpha = 0.05$, $\alpha/2 = 0.025$), el valor crítico en la tabla de la distribución $t$ con $9$ grados de libertad es:
		\[
			t_{9, \; 0.975} = 2.2622.
		\]

		\textbf{Cálculo del margen de error e intervalo:}
		\[
			E = t_{9, \; 0.975} \frac{s}{\sqrt{n}} = 2.2622 \cdot \frac{0.09}{\sqrt{10}} \approx 2.2622 \cdot \frac{0.09}{3.1623} \approx 2.2622 \cdot 0.02846 \approx 0.06438\text{ pulgadas}.
		\]
		El intervalo de confianza del $95\%$ es:
		\begin{align*}
			\text{IC}_{0.95}(\mu) &= [0.32 - 0.06438, \; 0.32 + 0.06438] \\
			&= [0.2556, \; 0.3844]\text{ pulgadas}.
		\end{align*}
		\textbf{Interpretación:} Con un $95\%$ de confianza, la profundidad promedio poblacional de dibujo remanente tras $50\,000\text{ millas}$ se encuentra entre $0.256\text{ pulgadas}$ y $0.384\text{ pulgadas}$.
	\end{solution}

	\question % Control de calidad de forjados — Población finita y factor corrector
	Para llevar a cabo un control de calidad sobre la resistencia a la rotura de los $N = 300$ forjados (suelos prefabricados) de una obra de construcción, se seleccionan aleatoriamente $n = 12$ forjados para pruebas de carga destructivas. El ensayo arrojó una resistencia media a la rotura de $\overline{x} = 350\text{ kg/cm}^2$ con una desviación estándar muestral de $s = 20\text{ kg/cm}^2$. Si se trabaja con un nivel de confianza del $90\%$:
	\begin{parts}
		\part ¿Ante qué tipo de muestreo nos encontramos y por qué debe emplearse el factor corrector de población finita?
		\part Suponiendo que la resistencia se distribuye normalmente, obtenga el intervalo de confianza para la resistencia media poblacional $\mu$.
	\end{parts}

	\begin{solution}
		\textbf{(a) Tipo de muestreo y justificación del factor corrector:}
		Dado que los ensayos de rotura son destructivos, los elementos ensayados no pueden reincorporarse al lote; por lo tanto, el muestreo es \textbf{irrestricto sin reposición}. Como la población total es finita ($N = 300$) y la fracción de muestreo es:
		\[
			f = \frac{n}{N} = \frac{12}{300} = 0.04 = 4\%,
		\]
		cercana o superior al umbral clásico del $5\%$, la independencia entre extracciones no se sostiene exactamente. Por ello, la varianza de la media muestral debe multiplicarse por el \emph{factor corrector de población finita} (FPC):
		\[
			\text{FPC} = \sqrt{\frac{N - n}{N - 1}} = \sqrt{\frac{300 - 12}{300 - 1}} = \sqrt{\frac{288}{299}} \approx \sqrt{0.96321} \approx 0.98143.
		\]

		\textbf{(b) Construcción del intervalo de confianza:}
		Como $X \sim \mathcal{N}(\mu, \sigma^2)$ con $\sigma^2$ desconocida y $n = 12$, empleamos la distribución $t$ de Student con $n - 1 = 11$ grados de libertad.
		Para un nivel de confianza del $90\%$ ($\alpha = 0.10$, $\alpha/2 = 0.05$):
		\[
			t_{11, \; 0.95} = 1.7959.
		\]
		El error estándar ajustado por población finita es:
		\[
			\widehat{\text{SE}}(\overline{X}) = \frac{s}{\sqrt{n}} \sqrt{\frac{N - n}{N - 1}} = \frac{20}{\sqrt{12}} \cdot 0.98143 \approx 5.7735 \cdot 0.98143 \approx 5.6663\text{ kg/cm}^2.
		\]
		El margen de error es:
		\[
			E = t_{11, \; 0.95} \cdot \widehat{\text{SE}}(\overline{X}) = 1.7959 \cdot 5.6663 \approx 10.176\text{ kg/cm}^2.
		\]
		Luego, el intervalo de confianza es:
		\begin{align*}
			\text{IC}_{0.90}(\mu) &= [350 - 10.176, \; 350 + 10.176] \\
			&= [339.824, \; 360.176]\text{ kg/cm}^2.
		\end{align*}
		\textbf{Interpretación:} Con un $90\%$ de confianza, la resistencia media a la rotura de los $300$ forjados del lote se encuentra entre $339.82\text{ kg/cm}^2$ y $360.18\text{ kg/cm}^2$.
	\end{solution}

	\question % Básculas de precisión (resueltos p.5) — Media con alta confianza
	Para calibrar el peso exacto de un patrón estándar en un laboratorio de metrología, se realizan $10$ pesadas independientes en básculas de precisión, obteniéndose las siguientes lecturas (en gramos):
	\[
		7.20, \quad 7.01, \quad 7.36, \quad 6.91, \quad 7.22, \quad 7.03, \quad 7.11, \quad 7.12, \quad 7.03, \quad 7.05.
	\]
	Asumiendo que las mediciones se distribuyen normalmente como $\mathcal{N}(\mu, \sigma^2)$, calcule un intervalo de confianza al nivel $\alpha = 0.001$ (confianza del $99.9\%$) para el peso exacto $\mu$.

	\begin{solution}
		\textbf{Estadísticos muestrales:}
		El tamaño de muestra es $n = 10$. Calculamos la media muestral y la cuasivarianza muestral:
		\begin{align*}
			\sum_{i=1}^{10} x_i &= 71.04 \implies \overline{x} = \frac{71.04}{10} = 7.1040\text{ g}, \\
			\sum_{i=1}^{10} (x_i - \overline{x})^2 &= 0.14884 \implies s^2 = \frac{0.14884}{9} \approx 0.016538 \implies s \approx 0.1286\text{ g}.
		\end{align*}

		\textbf{Estadístico pivotal y valor crítico:}
		Bajo normalidad con varianza desconocida, usamos $t_{n-1} = t_9$. Para un nivel de significancia $\alpha = 0.001$, tenemos $\alpha/2 = 0.0005$, de modo que el nivel de confianza acumulado es $1 - \alpha/2 = 0.9995$. De la tabla de la distribución $t$ de Student:
		\[
			t_{9, \; 0.9995} = 4.7809.
		\]

		\textbf{Cálculo del margen de error e intervalo:}
		\[
			E = t_{9, \; 0.9995} \frac{s}{\sqrt{n}} = 4.7809 \cdot \frac{0.1286}{\sqrt{10}} \approx 4.7809 \cdot 0.04067 \approx 0.1944\text{ g}.
		\]
		El intervalo de confianza al $99.9\%$ es:
		\begin{align*}
			\text{IC}_{0.999}(\mu) &= [7.1040 - 0.1944, \; 7.1040 + 0.1944] \\
			&= [6.9096, \; 7.2984]\text{ g}.
		\end{align*}
		\textbf{Interpretación:} Con un altísimo nivel de certeza del $99.9\%$, el verdadero peso del patrón metrológico se encuentra comprendido entre $6.91\text{ g}$ y $7.30\text{ g}$.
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
		\textbf{(a) Estimación puntual:}
		El estimador insesgado de máxima verosimilitud de la proporción poblacional $p$ es la proporción muestral:
		\[
			\widehat{p} = \frac{X}{n} = \frac{406}{965} \approx 0.420725 \approx 0.421 \quad (42.1\%).
		\]

		\textbf{(b) Error típico del estimador:}
		El error estándar estimado de la proporción muestral viene dado por:
		\[
			\widehat{\text{SE}}(\widehat{p}) = \sqrt{\frac{\widehat{p}(1 - \widehat{p})}{n}} = \sqrt{\frac{0.420725 \cdot (1 - 0.420725)}{965}} = \sqrt{\frac{0.243717}{965}} \approx \sqrt{0.00025256} \approx 0.01589 \approx 0.0159.
		\]

		\textbf{(c) Intervalo de confianza al 95\%:}
		Dado que $n\widehat{p} = 406 \ge 10$ y $n(1-\widehat{p}) = 559 \ge 10$, se aplica la aproximación normal asintótica de Wald. Para el $95\%$ de confianza, $z_{0.975} = 1.96$. El margen de error es:
		\[
			E = z_{0.975} \cdot \widehat{\text{SE}}(\widehat{p}) = 1.96 \cdot 0.01589 \approx 0.03115.
		\]
		El intervalo de confianza es:
		\begin{align*}
			\text{IC}_{0.95}(p) &= [0.4207 - 0.0312, \; 0.4207 + 0.0312] \\
			&= [0.3895, \; 0.4519] \approx [0.39, \; 0.45].
		\end{align*}
		\textbf{Interpretación:} Se tiene un $95\%$ de confianza en que entre el $39\%$ y el $45\%$ de la población adulta ha seguido alguna dieta en el quinquenio evaluado.

		\textbf{(d) Tamaño de muestra para un margen de error del 1\%:}
		Fijando el margen de error $E = 0.01$ y nivel de confianza del $95\%$ ($z = 1.96$), despejamos $n$ utilizando la estimación previa $\widehat{p} = 0.4207$:
		\[
			n = \frac{z^2 \cdot \widehat{p}(1 - \widehat{p})}{E^2} = \frac{(1.96)^2 \cdot 0.420725 \cdot (1 - 0.420725)}{(0.01)^2} = \frac{3.8416 \cdot 0.243717}{0.0001} \approx \frac{0.93625}{0.0001} \approx 9362.5.
		\]
		Redondeando siempre hacia arriba al entero superior inmediato para garantizar el margen deseado, se requiere encuestar a \textbf{$9363$ personas} (o $9365$ si se redondea $\widehat{p}=0.421$).
	\end{solution}

	\question % Lote de dispositivos fallados (Problema 11)
	Un fabricante de componentes electrónicos adquiere un gran lote de dispositivos usados y desea determinar la proporción $p$ de unidades defectuosas. Para ello, selecciona una muestra aleatoria de $n = 140$ componentes, encontrando que $35$ de ellos están defectuosos.
	\begin{parts}
		\part Calcule un intervalo de confianza del $99\%$ para la verdadera proporción poblacional $p$.
		\part ¿De qué tamaño deberá seleccionarse la muestra para que la proporción muestral no difiera de la proporción poblacional en más de $0.03$ con un nivel de confianza del $95\%$?
	\end{parts}

	\begin{solution}
		\textbf{(a) Intervalo de confianza al 99\%:}
		La proporción muestral observada es:
		\[
			\widehat{p} = \frac{35}{140} = 0.25 \quad (25\%).
		\]
		Para un nivel de confianza del $99\%$ ($\alpha = 0.01$), el cuantil normal es $z_{1 - \alpha/2} = z_{0.995} = 2.5758 \approx 2.58$.
		El error estándar de la proporción muestral es:
		\[
			\widehat{\text{SE}}(\widehat{p}) = \sqrt{\frac{0.25 \cdot (1 - 0.25)}{140}} = \sqrt{\frac{0.1875}{140}} \approx \sqrt{0.0013393} \approx 0.036596.
		\]
		El margen de error es:
		\[
			E = 2.5758 \cdot 0.036596 \approx 0.09426.
		\]
		Por tanto, el intervalo de confianza del $99\%$ es:
		\begin{align*}
			\text{IC}_{0.99}(p) &= [0.25 - 0.0943, \; 0.25 + 0.0943] \\
			&= [0.1557, \; 0.3443].
		\end{align*}
		Con un $99\%$ de confianza, la verdadera proporción de dispositivos defectuosos en el lote se ubica entre el $15.57\%$ y el $34.43\%$.

		\textbf{(b) Tamaño de muestra requerido:}
		Se exige un error máximo de $E = 0.03$ al $95\%$ de confianza ($z = 1.96$), empleando la información preliminar $\widehat{p} = 0.25$:
		\[
			n = \frac{z^2 \cdot \widehat{p}(1 - \widehat{p})}{E^2} = \frac{(1.96)^2 \cdot 0.25 \cdot 0.75}{(0.03)^2} = \frac{3.8416 \cdot 0.1875}{0.0009} = \frac{0.7203}{0.0009} \approx 800.33.
		\]
		Redondeando al entero superior, se deberá extraer una muestra de al menos \textbf{$801$ dispositivos}.
	\end{solution}

	\question % Comparación metodológica de dos muestreos para proporción (Problema 5)
	Para estimar la proporción $p$ de familias con ingresos anuales superiores a $80\,000\text{ euros}$ en una región, dos equipos de estadística realizan dos diseños de muestreo distintos bajo las mismas condiciones: idéntico tamaño de muestra $n$, muestreo aleatorio simple e idéntico nivel de confianza del $95.5\%$ ($z = 2$).
	\begin{itemize}
		\item En la ficha técnica del \textbf{Muestreo A}, al no disponerse de estudios previos, se asume el escenario conservador $p = q = 0.5$.
		\item En la ficha técnica del \textbf{Muestreo B}, se utiliza como estimador preliminar la proporción $\widehat{p}_{\text{piloto}}$ obtenida en un sondeo anterior, donde se registró que $\widehat{p}_{\text{piloto}} < 0.5$.
	\end{itemize}
	Responda fundamentando matemáticamente: ¿Cuál de los dos muestreos proporcionará un intervalo de confianza de menor amplitud? ¿Por qué? ¿Cuál de los dos enfoques es más riguroso y eficiente desde la perspectiva de la teoría de estimación?

	\begin{solution}
		\textbf{Análisis de la amplitud del intervalo:}
		La amplitud $L$ de un intervalo de confianza de Wald para la proporción poblacional con cuantil $z_{\alpha/2}$ y tamaño muestral $n$ es el doble del margen de error:
		\[
			L(p) = 2z_{\alpha/2} \sqrt{\frac{p(1 - p)}{n}}.
		\]
		Consideremos la función de dispersión cuadrática $g(p) = p(1 - p) = p - p^2$ definida sobre $p \in (0, 1)$.
		Derivando respecto a $p$:
		\[
			g'(p) = 1 - 2p = 0 \implies p = 0.5, \qquad g''(p) = -2 < 0.
		\]
		Por lo tanto, la función $g(p)$ es estrictamente cóncava y alcanza su \textbf{máximo absoluto} en $p = 0.5$, donde $g(0.5) = 0.25$. Para cualquier valor $p \neq 0.5$:
		\[
			p(1 - p) < 0.25 \implies \sqrt{p(1 - p)} < 0.5.
		\]

		\textbf{Comparación de amplitudes:}
		- En el \textbf{Muestreo A}: $L_A = 2z \sqrt{\frac{0.25}{n}} = \frac{z}{\sqrt{n}}$. Esta es la amplitud máxima posible (\emph{cota superior pesimista}).
		- En el \textbf{Muestreo B}: como $\widehat{p}_{\text{piloto}} \neq 0.5$, se tiene $\widehat{p}_{\text{piloto}}(1 - \widehat{p}_{\text{piloto}}) < 0.25$, lo que conduce a:
		\[
			L_B = 2z \sqrt{\frac{\widehat{p}_{\text{piloto}}(1 - \widehat{p}_{\text{piloto}})}{n}} < L_A.
		\]
		Por ende, el \textbf{Muestreo B produce un intervalo de menor amplitud} (mayor precisión).

		\textbf{Evaluación del rigor metodológico:}
		El Muestreo B es \textbf{más riguroso y eficiente}:
		1. Incorpora información a priori válida (estudio piloto), evitando el sobredimensionamiento innecesario de la varianza.
		2. Asignar $p = 0.5$ en el Muestreo A es una regla de seguridad ante la ignorancia total, pero sobrestima el error estándar cuando la proporción real difiere sensiblemente del $50\%$, dando un intervalo artificialmente ancho.
	\end{solution}

	\question % Recién nacidos varones (resueltos p.5)
	En un estudio demográfico llevado a cabo en un hospital materno-infantil, se registró el sexo de $n = 123$ nacimientos consecutivos, encontrándose que $67$ de los recién nacidos fueron varones.
	Calcule un intervalo de confianza al nivel $\alpha = 0.05$ (confianza del $95\%$) para la probabilidad $p$ de que un recién nacido en dicha población sea varón.

	\begin{solution}
		\textbf{Parámetros muestrales:}
		El número de ensayos es $n = 123$ y los éxitos observados son $x = 67$. La proporción muestral es:
		\[
			\widehat{p} = \frac{67}{123} \approx 0.544715 \quad (54.47\%).
		\]

		\textbf{Verificación de condiciones y estadístico pivotal:}
		Se tiene $n\widehat{p} = 67 \ge 5$ y $n(1-\widehat{p}) = 56 \ge 5$. Empleando la distribución normal asintótica al nivel de confianza del $95\%$ ($\alpha = 0.05$), el valor crítico es $z_{0.975} = 1.96$.

		\textbf{Cálculo del error estándar y del intervalo:}
		\[
			\widehat{\text{SE}}(\widehat{p}) = \sqrt{\frac{\widehat{p}(1 - \widehat{p})}{n}} = \sqrt{\frac{0.544715 \cdot 0.455285}{123}} = \sqrt{\frac{0.248001}{123}} \approx \sqrt{0.0020163} \approx 0.044903.
		\]
		El margen de error es:
		\[
			E = 1.96 \cdot 0.044903 \approx 0.08801.
		\]
		El intervalo de confianza al $95\%$ resulta:
		\begin{align*}
			\text{IC}_{0.95}(p) &= [0.5447 - 0.0880, \; 0.5447 + 0.0880] \\
			&= [0.4567, \; 0.6327].
		\end{align*}
		\textbf{Interpretación:} Con un $95\%$ de confianza, la verdadera proporción de recién nacidos varones en la población se encuentra entre el $45.67\%$ y el $63.27\%$. Dado que el valor estándar demográfico internacional ($p \approx 0.51$) está contenido en el intervalo, la muestra es compatible con la tasa natural esperada.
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
		\textbf{(a) Intervalo de confianza para la varianza $\sigma^2$:}
		Sea $X \sim \mathcal{N}(\mu, \sigma^2)$ el volumen de llenado con $n = 20$ y $s^2 = 0.0153$. El estadístico pivotal para la varianza poblacional bajo normalidad es:
		\[
			Q = \frac{(n - 1)S^2}{\sigma^2} \sim \chi_{n-1}^2 = \chi_{19}^2.
		\]
		Para un nivel de confianza del $95\%$ ($\alpha = 0.05$), determinamos los cuantiles inferior y superior de la distribución Chi-cuadrado con $19$ grados de libertad:
		\[
			\chi_{19, \; 0.025}^2 = 8.9065, \qquad \chi_{19, \; 0.975}^2 = 32.8523.
		\]
		La probabilidad pivotal establece:
		\[
			\mathbb{P}\left( \chi_{19, \; 0.025}^2 \le \frac{(n-1)S^2}{\sigma^2} \le \chi_{19, \; 0.975}^2 \right) = 0.95 \implies \frac{(n-1)s^2}{\chi_{19, \; 0.975}^2} \le \sigma^2 \le \frac{(n-1)s^2}{\chi_{19, \; 0.025}^2}.
		\]
		Calculando el numerador: $(n - 1)s^2 = 19 \cdot 0.0153 = 0.2907$.
		Los extremos del intervalo para $\sigma^2$ son:
		\[
			\text{Límite inferior} = \frac{0.2907}{32.8523} \approx 0.0088487\text{ oz}^2, \qquad \text{Límite superior} = \frac{0.2907}{8.9065} \approx 0.032639\text{ oz}^2.
		\]
		Por tanto:
		\[
			\text{IC}_{0.95}(\sigma^2) = [0.00885, \; 0.03264]\text{ oz}^2.
		\]

		\textbf{(b) Intervalo para la desviación estándar $\sigma$ y juicio de calidad:}
		Tomando la raíz cuadrada (transformación monótona creciente):
		\[
			\text{IC}_{0.95}(\sigma) = \left[ \sqrt{0.0088487}, \; \sqrt{0.032639} \right] = [0.09407, \; 0.18066]\text{ onzas}.
		\]
		\textbf{Juicio de calidad:} Como el intervalo $[0.0941, \; 0.1807]$ contiene valores mayores a $0.15\text{ onzas}$ (el límite superior alcanza $0.1807 > 0.15$), no es posible asegurar con un $95\%$ de confianza que la máquina cumpla con la especificación requerida de $\sigma < 0.15$. Se recomienda calibrar el equipo de embotellado.
	\end{solution}

	\question % Proceso de fabricación con media conocida mu=0 (resueltos p.6)
	En un proceso de torneado de precisión, el error de desviación radial respecto al centro teórico nominal sigue una distribución normal $\mathcal{N}(\mu, \sigma^2)$ con media conocida $\mu = 0\text{ mm}$. A partir de una muestra de $n = 9$ piezas seleccionadas en la línea de montaje, se registraron las siguientes desviaciones:
	\[
		1.2, \quad -2.2, \quad -3.1, \quad -0.2, \quad 0.5, \quad 0.6, \quad -2.1, \quad 2.2, \quad 1.3.
	\]
	Deduzca el estadístico pivotal apropiado aprovechando el conocimiento de $\mu = 0$ y determine un intervalo de confianza al nivel $\alpha = 0.05$ ($95\%$ de confianza) para la varianza $\sigma^2$.

	\begin{solution}
		\textbf{Deducción del estadístico pivotal:}
		Como cada observación $X_i \sim \mathcal{N}(0, \sigma^2)$ de forma independiente, las variables tipificadas satisfacen:
		\[
			\frac{X_i}{\sigma} \sim \mathcal{N}(0, 1) \implies \left(\frac{X_i}{\sigma}\right)^2 \sim \chi_1^2.
		\]
		Por la propiedad reproductiva de la distribución Chi-cuadrado:
		\[
			Q = \sum_{i=1}^n \left(\frac{X_i - \mu}{\sigma}\right)^2 = \frac{\sum_{i=1}^n X_i^2}{\sigma^2} \sim \chi_n^2 = \chi_9^2.
		\]
		Nótese que se disponen de $n = 9$ grados de libertad completos (y no $n - 1 = 8$), dado que no se requiere estimar la media con $\overline{X}$.

		\textbf{Cálculo de la suma de cuadrados y valores críticos:}
		\begin{align*}
			\sum_{i=1}^9 x_i^2 &= (1.2)^2 + (-2.2)^2 + (-3.1)^2 + (-0.2)^2 + (0.5)^2 + (0.6)^2 + (-2.1)^2 + (2.2)^2 + (1.3)^2 \\
			&= 1.44 + 4.84 + 9.61 + 0.04 + 0.25 + 0.36 + 4.41 + 4.84 + 1.69 = 27.48.
		\end{align*}
		Para un nivel de confianza del $95\%$ ($\alpha = 0.05$) con $9$ grados de libertad:
		\[
			\chi_{9, \; 0.025}^2 = 2.7004, \qquad \chi_{9, \; 0.975}^2 = 19.0228.
		\]

		\textbf{Cálculo del intervalo de confianza:}
		\[
			\text{IC}_{0.95}(\sigma^2) = \left[ \frac{\sum x_i^2}{\chi_{9, \; 0.975}^2}, \; \frac{\sum x_i^2}{\chi_{9, \; 0.025}^2} \right] = \left[ \frac{27.48}{19.0228}, \; \frac{27.48}{2.7004} \right] = [1.4446, \; 10.1763]\text{ mm}^2.
		\]
		\textbf{Interpretación:} Con un $95\%$ de confianza, la verdadera varianza del proceso con centro nominal cero se encuentra entre $1.44\text{ mm}^2$ y $10.18\text{ mm}^2$.
	\end{solution}

	\question % Cromatógrafo y precisión analítica (resueltos p.9)
	Un laboratorio químico sospecha que un cromatógrafo de gases ha perdido precisión analítica. Para verificarlo, se realizan $8$ mediciones independientes sobre una muestra patrón de referencia certificada al $90\%$, obteniendo los siguientes porcentajes:
	\[
		93.3, \quad 86.8, \quad 90.4, \quad 90.1, \quad 94.9, \quad 91.6, \quad 92.3, \quad 96.5.
	\]
	Asumiendo normalidad en los errores analíticos, construya un intervalo de confianza al nivel del $95\%$ para la varianza $\sigma^2$ y la desviación estándar $\sigma$. ¿Es aceptable la precisión del instrumento?

	\begin{solution}
		\textbf{Estadísticos muestrales:}
		Para $n = 8$ mediciones:
		\begin{align*}
			\sum_{i=1}^8 x_i &= 735.9 \implies \overline{x} = \frac{735.9}{8} = 91.9875\%, \\
			\sum_{i=1}^8 (x_i - \overline{x})^2 &= 59.88875 \implies s^2 = \frac{59.88875}{7} \approx 8.5555, \quad s \approx 2.9250.
		\end{align*}

		\textbf{Estadístico pivotal y cuantiles Chi-cuadrado:}
		Con $n - 1 = 7$ grados de libertad y confianza del $95\%$ ($\alpha = 0.05$):
		\[
			\chi_{7, \; 0.025}^2 = 1.6899, \qquad \chi_{7, \; 0.975}^2 = 16.0128.
		\]
		El intervalo para $\sigma^2$ se calcula como:
		\[
			\text{IC}_{0.95}(\sigma^2) = \left[ \frac{(n-1)s^2}{\chi_{7, \; 0.975}^2}, \; \frac{(n-1)s^2}{\chi_{7, \; 0.025}^2} \right] = \left[ \frac{59.8888}{16.0128}, \; \frac{59.8888}{1.6899} \right] = [3.7401, \; 35.4393].
		\]
		Extrayendo raíces cuadradas para la desviación típica:
		\[
			\text{IC}_{0.95}(\sigma) = \left[ \sqrt{3.7401}, \; \sqrt{35.4393} \right] = [1.9339, \; 5.9531]\%.
		\]
		\textbf{Conclusión:} La dispersión del cromatógrafo oscila entre $1.93\%$ y $5.95\%$. Al tratarse de una solución de referencia de alta pureza, una desviación estándar de hasta $6\%$ refleja una dispersión excesiva; en consecuencia, se concluye que la precisión del cromatógrafo es insuficiente y el equipo requiere mantenimiento técnico.
	\end{solution}

	\question % Rugosidad titanio — Cociente de varianzas F-Snedecor (Problema 10)
	Una compañía aeronáutica fabrica álabes para turbinas en una aleación de titanio. La operación de terminado incluye un proceso de esmerilado superficial. Se dispone de dos procesos alternativos (Proceso 1 y Proceso 2) que producen la misma rugosidad superficial promedio. Con el objetivo de seleccionar el proceso con menor variabilidad, se toman muestras aleatorias independientes:
	\begin{itemize}
		\item Proceso 1: $n_1 = 12$ piezas con desviación estándar muestral $s_1 = 5.1\text{ micropulgadas}$.
		\item Proceso 2: $n_2 = 15$ piezas con desviación estándar muestral $s_2 = 4.7\text{ micropulgadas}$.
	\end{itemize}
	Asumiendo que la rugosidad en ambos procesos sigue distribuciones normales independientes, halle un intervalo de confianza al $90\%$ para el cociente de varianzas $\frac{\sigma_1^2}{\sigma_2^2}$. ¿Puede afirmarse que alguno de los dos procesos presenta una variabilidad significativamente menor?

	\begin{solution}
		\textbf{Identificación del modelo estadístico:}
		Sean $X_1 \sim \mathcal{N}(\mu_1, \sigma_1^2)$ y $X_2 \sim \mathcal{N}(\mu_2, \sigma_2^2)$ independientes. Las cuasivarianzas muestrales son $s_1^2 = (5.1)^2 = 26.01$ y $s_2^2 = (4.7)^2 = 22.09$. El cociente muestral es:
		\[
			\frac{s_1^2}{s_2^2} = \frac{26.01}{22.09} \approx 1.17746.
		\]

		\textbf{Estadístico pivotal F de Fisher-Snedecor:}
		Bajo normalidad e independencia:
		\[
			F = \frac{S_1^2 / \sigma_1^2}{S_2^2 / \sigma_2^2} \sim \mathcal{F}_{\nu_1, \nu_2} = \mathcal{F}_{n_1-1, \; n_2-1} = \mathcal{F}_{11, 14}.
		\]
		Para un nivel de confianza del $90\%$ ($\alpha = 0.10$, $\alpha/2 = 0.05$):
		\begin{align*}
			F_{11, 14, \; 0.95} &\approx 2.5655, \\
			F_{11, 14, \; 0.05} &= \frac{1}{F_{14, 11, \; 0.95}} = \frac{1}{2.7386} \approx 0.36515.
		\end{align*}

		\textbf{Construcción del intervalo de confianza para $\sigma_1^2 / \sigma_2^2$:}
		A partir de la relación pivotal:
		\[
			\mathbb{P}\left( F_{11, 14, \; 0.05} \le \frac{S_1^2 / \sigma_1^2}{S_2^2 / \sigma_2^2} \le F_{11, 14, \; 0.95} \right) = 0.90,
		\]
		se despeja el cociente de varianzas:
		\[
			\text{IC}_{0.90}\left(\frac{\sigma_1^2}{\sigma_2^2}\right) = \left[ \frac{s_1^2}{s_2^2} \frac{1}{F_{11, 14, \; 0.95}}, \; \frac{s_1^2}{s_2^2} F_{14, 11, \; 0.95} \right].
		\]
		Sustituyendo los valores numéricos:
		\begin{align*}
			\text{Límite inferior} &= \frac{1.17746}{2.5655} \approx 0.45895, \\
			\text{Límite superior} &= 1.17746 \cdot 2.7386 \approx 3.2246.
		\end{align*}
		Luego:
		\[
			\text{IC}_{0.90}\left(\frac{\sigma_1^2}{\sigma_2^2}\right) = [0.4590, \; 3.2246].
		\]
		\textbf{Interpretación:} Con un $90\%$ de confianza, el cociente entre las varianzas de ambos procesos se ubica entre $0.46$ y $3.22$. Dado que el valor $1$ está holgadamente incluido dentro del intervalo ($0.46 \le 1 \le 3.22$), \textbf{no existe evidencia estadística suficiente} para afirmar que uno de los procesos de esmerilado tenga una variabilidad distinta a la del otro.

	\end{solution}

	% =========================================================================
	% BLOQUE 4: INTERVALOS DE CONFIANZA PARA LA DIFERENCIA DE MEDIAS
	% =========================================================================

	\question % FEV1 Medicamentos pareados (Problema 7) — Muestras dependientes
	Se desea comparar el efecto broncodilatador de un nuevo fármaco $X$ frente a un medicamento estándar $Y$ en pacientes con insuficiencia respiratoria. Se seleccionaron $n = 14$ pacientes a los que se administraron ambos tratamientos en períodos consecutivos de un mes de manera cruzada y aleatorizada. En la cuarta semana de cada fármaco se midió el volumen espiratorio forzado en un segundo ($\text{FEV}_1$, en litros), obteniéndose las siguientes diferencias individuales $D_i = X_i - Y_i$:
	\begin{center}
	\begin{tabular}{lcccccccccccccc}
		\toprule
		\textbf{Paciente} & 1 & 2 & 3 & 4 & 5 & 6 & 7 & 8 & 9 & 10 & 11 & 12 & 13 & 14 \\
		\midrule
		$X_i$ & 2.9 & 4.0 & 3.4 & 3.2 & 3.8 & 5.2 & 3.9 & 3.9 & 2.5 & 6.5 & 5.5 & 4.0 & 5.3 & 4.3 \\
		$Y_i$ & 3.9 & 3.9 & 3.3 & 4.3 & 3.2 & 3.5 & 2.7 & 2.4 & 3.6 & 2.1 & 4.0 & 3.9 & 4.0 & 2.3 \\
		$D_i = X_i - Y_i$ & -1.0 & 0.1 & 0.1 & -1.1 & 0.6 & 1.7 & 1.2 & 1.5 & -1.1 & 4.4 & 1.5 & 0.1 & 1.3 & 2.0 \\
		\bottomrule
	\end{tabular}
	\end{center}
	Asumiendo normalidad en las diferencias, determine un intervalo de confianza al $90\%$ para la diferencia media poblacional de capacidad espiratoria $\mu_D = \mu_X - \mu_Y$. ¿Demuestra el nuevo fármaco una mejora significativa?

	\begin{solution}
		\textbf{Estructura de datos pareados:}
		Dado que ambas mediciones proceden de los mismos sujetos evaluados en condiciones alternas, las muestras no son independientes sino \textbf{pareadas}. El análisis se reduce al estudio univariado de la variable diferencia $D = X - Y \sim \mathcal{N}(\mu_D, \sigma_D^2)$.

		\textbf{Estadísticos muestrales de las diferencias:}
		Para $n = 14$:
		\begin{align*}
			\sum_{i=1}^{14} d_i &= 11.3 \implies \overline{d} = \frac{11.3}{14} \approx 0.80714\text{ L}, \\
			\sum_{i=1}^{14} (d_i - \overline{d})^2 &= 28.5693 \implies s_D^2 = \frac{28.5693}{13} \approx 2.1976 \implies s_D \approx 1.4824\text{ L}.
		\end{align*}

		\textbf{Estadístico pivotal y cuantil crítico:}
		Con varianza $\sigma_D^2$ desconocida y $n = 14$:
		\[
			T = \frac{\overline{D} - \mu_D}{S_D / \sqrt{n}} \sim t_{n-1} = t_{13}.
		\]
		Para un nivel de confianza del $90\%$ ($\alpha = 0.10$, $\alpha/2 = 0.05$):
		\[
			t_{13, \; 0.95} = 1.7709.
		\]

		\textbf{Cálculo del margen de error e intervalo:}
		\[
			E = t_{13, \; 0.95} \frac{s_D}{\sqrt{n}} = 1.7709 \cdot \frac{1.4824}{\sqrt{14}} \approx 1.7709 \cdot \frac{1.4824}{3.7417} \approx 1.7709 \cdot 0.3962 \approx 0.7016\text{ L}.
		\]
		El intervalo de confianza al $90\%$ es:
		\begin{align*}
			\text{IC}_{0.90}(\mu_D) &= [0.8071 - 0.7016, \; 0.8071 + 0.7016] \\
			&= [0.1055, \; 1.5088]\text{ L}.
		\end{align*}
		\textbf{Interpretación y conclusión clínica:} Con un $90\%$ de confianza, el incremento medio en el volumen espiratorio $\text{FEV}_1$ atribuible al nuevo medicamento oscila entre $0.11\text{ L}$ y $1.51\text{ L}$. Puesto que el intervalo es \textbf{estrictamente positivo} y no contiene el cero ($0 \notin [0.11, 1.51]$), se concluye que el nuevo fármaco produce una mejora estadísticamente significativa en la capacidad pulmonar de los pacientes.
	\end{solution}

	\question % Motores A y B (Problema 13) — Varianzas poblacionales conocidas
	En un estudio comparativo de eficiencia energética automotriz, se contrastó el rendimiento de combustible (en millas por galón, mpg) de dos motores, tipo A y tipo B, bajo idénticas condiciones de laboratorio:
	\begin{itemize}
		\item Motor A: $n_A = 50$ pruebas, media muestral $\overline{x}_A = 36\text{ mpg}$ y desviación estándar poblacional conocida $\sigma_A = 6\text{ mpg}$.
		\item Motor B: $n_B = 75$ pruebas, media muestral $\overline{x}_B = 42\text{ mpg}$ y desviación estándar poblacional conocida $\sigma_B = 8\text{ mpg}$.
	\end{itemize}
	Calcule un intervalo de confianza del $96\%$ para la diferencia de medias poblacionales $\mu_B - \mu_A$.

	\begin{solution}
		\textbf{Identificación del modelo estadístico:}
		Las muestras son independientes con tamaños $n_A = 50$ y $n_B = 75$. Dado que las desviaciones estándar poblacionales $\sigma_A = 6$ y $\sigma_B = 8$ son conocidas, el estimador puntual insesgado de la diferencia de medias es:
		\[
			\overline{X}_B - \overline{X}_A = 42 - 36 = 6\text{ mpg}.
		\]

		\textbf{Estadístico pivotal y valor crítico:}
		Por el Teorema del Límite Central y propiedades de la distribución normal:
		\[
			Z = \frac{(\overline{X}_B - \overline{X}_A) - (\mu_B - \mu_A)}{\sqrt{\frac{\sigma_A^2}{n_A} + \frac{\sigma_B^2}{n_B}}} \sim \mathcal{N}(0, 1).
		\]
		Para una confianza del $96\%$ ($\alpha = 0.04$, $\alpha/2 = 0.02$), el cuantil normal satisface:
		\[
			z_{1 - \alpha/2} = z_{0.98} \approx 2.0537.
		\]

		\textbf{Cálculo del error estándar y margen de error:}
		\[
			\text{SE}(\overline{X}_B - \overline{X}_A) = \sqrt{\frac{\sigma_A^2}{n_A} + \frac{\sigma_B^2}{n_B}} = \sqrt{\frac{6^2}{50} + \frac{8^2}{75}} = \sqrt{\frac{36}{50} + \frac{64}{75}} = \sqrt{0.72 + 0.85333} = \sqrt{1.57333} \approx 1.2543\text{ mpg}.
		\]
		El margen de error es:
		\[
			E = z_{0.98} \cdot \text{SE} = 2.0537 \cdot 1.2543 \approx 2.5761\text{ mpg}.
		\]
		El intervalo de confianza al $96\%$ es:
		\begin{align*}
			\text{IC}_{0.96}(\mu_B - \mu_A) &= [6 - 2.5761, \; 6 + 2.5761] \\
			&= [3.4239, \; 8.5761]\text{ mpg}.
		\end{align*}
		\textbf{Interpretación:} Con un nivel de confianza del $96\%$, se estima que el motor tipo B rinde en promedio entre $3.42\text{ mpg}$ y $8.58\text{ mpg}$ más que el motor tipo A.
	\end{solution}

	\question % Control de calidad semanal (resueltos p.10) — Varianzas iguales desconocidas (Pooled)
	En el departamento de control de calidad de una planta metalmecánica se desea determinar si se produjo un descenso en la calidad media de la producción entre dos semanas consecutivas (Semana 1 y Semana 2) tras una avería registrada durante el fin de semana. La calidad se mide en una escala de $0$ a $100$ puntos en muestras independientes de $8$ artículos por semana:
	\begin{align*}
		\text{Semana 1: } & 93, \; 86, \; 90, \; 90, \; 94, \; 91, \; 92, \; 96 \\
		\text{Semana 2: } & 93, \; 87, \; 97, \; 90, \; 88, \; 87, \; 84, \; 93
	\end{align*}
	Suponiendo que las puntuaciones se distribuyen normalmente con varianzas poblacionales iguales ($\sigma_1^2 = \sigma_2^2$), construya un intervalo de confianza del $95\%$ para la diferencia de medias $\mu_1 - \mu_2$. ¿Hubo un descenso significativo de la calidad?

	\begin{solution}
		\textbf{Estadísticos muestrales por grupo:}
		Para cada muestra de tamaño $n_1 = n_2 = 8$:
		\begin{itemize}
			\item Semana 1: $\overline{x}_1 = \frac{732}{8} = 91.50$, $\sum (x_{1i} - \overline{x}_1)^2 = 64 \implies s_1^2 = \frac{64}{7} \approx 9.1429$.
			\item Semana 2: $\overline{x}_2 = \frac{719}{8} = 89.875$, $\sum (x_{2i} - \overline{x}_2)^2 = 124.875 \implies s_2^2 = \frac{124.875}{7} \approx 17.8393$.
		\end{itemize}
		Diferencia de medias muestrales: $\overline{x}_1 - \overline{x}_2 = 91.50 - 89.875 = 1.625$.

		\textbf{Varianza combinada (Pooled Variance):}
		Bajo la hipótesis de homogeneidad de varianzas, el estimador común insesgado de $\sigma^2$ con $\nu = n_1 + n_2 - 2 = 14$ grados de libertad es:
		\[
			s_p^2 = \frac{(n_1 - 1)s_1^2 + (n_2 - 1)s_2^2}{n_1 + n_2 - 2} = \frac{64 + 124.875}{14} = \frac{188.875}{14} \approx 13.4911 \implies s_p \approx 3.6730.
		\]

		\textbf{Estadístico pivotal y cuantil crítico:}
		\[
			T = \frac{(\overline{X}_1 - \overline{X}_2) - (\mu_1 - \mu_2)}{S_p \sqrt{\frac{1}{n_1} + \frac{1}{n_2}}} \sim t_{14}.
		\]
		Para un nivel de confianza del $95\%$ ($\alpha = 0.05$, $\alpha/2 = 0.025$), el cuantil es $t_{14, \; 0.975} = 2.1448$.

		\textbf{Cálculo del margen de error e intervalo:}
		\[
			E = t_{14, \; 0.975} \cdot s_p \sqrt{\frac{1}{8} + \frac{1}{8}} = 2.1448 \cdot 3.6730 \cdot \sqrt{0.25} = 2.1448 \cdot 3.6730 \cdot 0.5 \approx 3.9389.
		\]
		El intervalo de confianza al $95\%$ para $\mu_1 - \mu_2$ es:
		\begin{align*}
			\text{IC}_{0.95}(\mu_1 - \mu_2) &= [1.625 - 3.9389, \; 1.625 + 3.9389] \\
			&= [-2.3139, \; 5.5639].
		\end{align*}
		\textbf{Conclusión:} El intervalo contiene holgadamente el valor $0$ (oscila desde $-2.31$ hasta $+5.56$). Por consiguiente, \textbf{no existe evidencia estadística} para afirmar que la avería produjo un descenso significativo en la calidad media de los artículos.
	\end{solution}

	% =========================================================================
	% BLOQUE 5: OTRAS ESTIMACIONES POR INTERVALO Y TAMAÑOS MUESTRALES
	% =========================================================================

	\question % Caries en niños — Diferencia de proporciones (Problema 8)
	Se llevó a cabo una investigación epidemiológica para evaluar la efectividad de un plan de odontología preventiva contra la caries en niños de edad escolar. Se conformaron dos grupos independientes: un grupo de control (niños que no siguieron el plan) y un grupo de prevención (niños incorporados al plan). Los resultados observados fueron:
	\begin{center}
	\begin{tabular}{lccc}
		\toprule
		\textbf{Grupo} & \textbf{Con caries} & \textbf{Sin caries} & \textbf{Total evaluados} \\
		\midrule
		Grupo Control & $10$ & $26$ & $n_1 = 36$ \\
		Grupo Prevención & $6$ & $32$ & $n_2 = 38$ \\
		\bottomrule
	\end{tabular}
	\end{center}
	Calcule un intervalo de confianza del $95\%$ para la diferencia entre la proporción de caries del grupo control y la del grupo de prevención ($p_1 - p_2$). Interprete el resultado.

	\begin{solution}
		\textbf{Proporciones muestrales:}
		\begin{align*}
			\widehat{p}_1 &= \frac{10}{36} \approx 0.27778 \quad (27.78\%), \\
			\widehat{p}_2 &= \frac{6}{38} \approx 0.15789 \quad (15.79\%).
		\end{align*}
		Diferencia muestral: $\widehat{p}_1 - \widehat{p}_2 \approx 0.27778 - 0.15789 = 0.11989 \approx 0.1199$.

		\textbf{Estadístico pivotal asintótico:}
		Dado que las muestras son independientes, el estimador de la varianza de la diferencia de proporciones es:
		\begin{align*}
			\widehat{\text{SE}}(\widehat{p}_1 - \widehat{p}_2) &= \sqrt{\frac{\widehat{p}_1(1 - \widehat{p}_1)}{n_1} + \frac{\widehat{p}_2(1 - \widehat{p}_2)}{n_2}} \\
			&= \sqrt{\frac{0.27778 \cdot 0.72222}{36} + \frac{0.15789 \cdot 0.84211}{38}} \\
			&= \sqrt{\frac{0.20062}{36} + \frac{0.13296}{38}} = \sqrt{0.0055727 + 0.0034990} = \sqrt{0.0090717} \approx 0.095246.
		\end{align*}
		Para un nivel de confianza del $95\%$ ($\alpha = 0.05$), $z_{0.975} = 1.96$. El margen de error es:
		\[
			E = 1.96 \cdot 0.095246 \approx 0.18668.
		\]

		\textbf{Intervalo de confianza:}
		\begin{align*}
			\text{IC}_{0.95}(p_1 - p_2) &= [0.1199 - 0.1867, \; 0.1199 + 0.1867] \\
			&= [-0.0668, \; 0.3066].
		\end{align*}
		\textbf{Interpretación:} Con un $95\%$ de confianza, la diferencia de prevalencia de caries oscila entre $-6.7\%$ y $+30.7\%$. Debido a que el intervalo incluye el cero ($0 \in [-0.067, 0.307]$), \textbf{la muestra actual no demuestra de forma concluyente} una reducción estadísticamente significativa al nivel del $95\%$. Se sugiere ampliar el tamaño muestral para incrementar la potencia estadística de la prueba.
	\end{solution}

	\question % Vacuna contra la gripe — Diferencia de proporciones con muestras grandes (Problema 12)
	En un ensayo clínico a gran escala para evaluar la eficacia de una nueva vacuna profiláctica contra la influenza, se administró el biológico a una muestra aleatoria de $n_1 = 3000$ sujetos, de los cuales únicamente $13$ contrajeron la gripe. En paralelo, un grupo de control no vacunado compuesto por $n_2 = 2500$ sujetos seleccionados al azar registró $170$ personas contagiadas.
	Construya un intervalo de confianza al nivel del $95\%$ para la diferencia entre la proporción de contagios en el grupo vacunado y el no vacunado ($p_{\text{vac}} - p_{\text{ctrl}}$). Interprete el impacto epidemiológico del resultado.

	\begin{solution}
		\textbf{Parámetros muestrales:}
		\begin{align*}
			\widehat{p}_1 &= \frac{13}{3000} \approx 0.004333 \quad (0.433\%), \\
			\widehat{p}_2 &= \frac{170}{2500} = 0.068000 \quad (6.800\%).
		\end{align*}
		La diferencia de proporciones observada es:
		\[
			\widehat{p}_1 - \widehat{p}_2 = 0.004333 - 0.068000 = -0.063667 \approx -6.37\%.
		\]

		\textbf{Error estándar e intervalo asintótico:}
		Con muestras grandes ($n_1 = 3000, n_2 = 2500$), calculamos el error estándar:
		\begin{align*}
			\widehat{\text{SE}} &= \sqrt{\frac{0.004333 \cdot (1 - 0.004333)}{3000} + \frac{0.068000 \cdot (1 - 0.068000)}{2500}} \\
			&= \sqrt{\frac{0.004314}{3000} + \frac{0.063376}{2500}} = \sqrt{0.000001438 + 0.000025350} = \sqrt{0.000026788} \approx 0.0051757.
		\end{align*}
		Para un nivel de confianza del $95\%$, $z_{0.975} = 1.96$. El margen de error es:
		\[
			E = 1.96 \cdot 0.0051757 \approx 0.010144.
		\]
		El intervalo de confianza del $95\%$ es:
		\begin{align*}
			\text{IC}_{0.95}(p_1 - p_2) &= [-0.063667 - 0.010144, \; -0.063667 + 0.010144] \\
			&= [-0.07381, \; -0.05352] \approx [-7.38\%, \; -5.35\%].
		\end{align*}
		\textbf{Interpretación e impacto epidemiológico:} El intervalo se encuentra \textbf{enteramente por debajo de cero}. Con un $95\%$ de confianza, la vacuna reduce la incidencia de gripe entre $5.35$ y $7.38$ puntos porcentuales absolutos, evidenciando un efecto protector profiláctico altamente significativo.
	\end{solution}

	\question % Determinación de tamaño muestral para proporción con lote de piezas (resueltos p.11)
	El jefe de control de recepción de una planta de ensamblaje recibe un lote de $N = 2000$ piezas metálicas. El fabricante sostiene que en el lote no hay más de un $5\%$ de piezas defectuosas ($p \le 0.05$).
	\begin{parts}
		\part ¿Cuántas piezas se deben inspeccionar para estimar la proporción poblacional de defectuosos con un margen de error no mayor a $E = 0.05$ y una confianza del $95\%$, si se toma como referencia la cota máxima informada por el proveedor ($p = 0.05$)?
		\part ¿Cuál sería el tamaño de muestra requerido si no se dispusiera de ninguna información a priori sobre la calidad del lote?
		\part Si se toma una muestra de $n = 100$ artículos y se encuentran $4$ defectuosos, construya un intervalo de confianza al $95\%$ para la proporción del lote. ¿Debe aceptarse la aseveración del fabricante?
	\end{parts}

	\begin{solution}
		\textbf{(a) Tamaño de muestra con información a priori ($p = 0.05$):}
		Con $E = 0.05$ y confianza del $95\%$ ($z = 1.96$):
		\[
			n_0 = \frac{z^2 p(1 - p)}{E^2} = \frac{(1.96)^2 \cdot 0.05 \cdot 0.95}{(0.05)^2} = \frac{3.8416 \cdot 0.0475}{0.0025} = \frac{0.182476}{0.0025} \approx 72.99.
		\]
		Ajustando por población finita ($N = 2000$):
		\[
			n = \frac{n_0}{1 + \frac{n_0 - 1}{N}} = \frac{73}{1 + \frac{72}{2000}} = \frac{73}{1.036} \approx 70.46 \implies \mathbf{71\text{ piezas}}.
		\]

		\textbf{(b) Tamaño de muestra en el caso más desfavorable ($p = 0.5$):}
		Bajo ignorancia total sobre $p$:
		\[
			n_0 = \frac{(1.96)^2 \cdot 0.25}{(0.05)^2} = \frac{0.9604}{0.0025} = 384.16.
		\]
		Ajustando por población finita:
		\[
			n = \frac{384.16}{1 + \frac{383.16}{2000}} = \frac{384.16}{1.19158} \approx 322.4 \implies \mathbf{323\text{ piezas}}.
		\]

		\textbf{(c) Intervalo con muestra de $n = 100$ y $x = 4$ defectuosos:}
		La proporción muestral es $\widehat{p} = \frac{4}{100} = 0.04$. El error estándar con factor corrector de población finita es:
		\[
			\widehat{\text{SE}}(\widehat{p}) = \sqrt{\frac{\widehat{p}(1 - \widehat{p})}{n}} \sqrt{\frac{N - n}{N - 1}} = \sqrt{\frac{0.04 \cdot 0.96}{100}} \sqrt{\frac{1900}{1999}} = \sqrt{0.000384} \cdot \sqrt{0.95047} \approx 0.019596 \cdot 0.9749 \approx 0.01910.
		\]
		El margen de error al $95\%$ es $E = 1.96 \cdot 0.01910 \approx 0.03744$.
		El intervalo de confianza es:
		\[
			\text{IC}_{0.95}(p) = [0.04 - 0.0374, \; 0.04 + 0.0374] = [0.0026, \; 0.0774].
		\]
		\textbf{Conclusión:} El intervalo $[0.26\%, \; 7.74\%]$ cubre holgadamente el $5\%$ reclamado por el fabricante, por lo que su afirmación es admisible y compatible con la evidencia muestral.
	\end{solution}

	\question % Determinación de tamaño muestral para la media (resueltos p.6)
	En un experimento de laboratorio de física nuclear se busca medir con extrema exactitud la vida media $\mu$ de una partícula inestable. Se sabe por mediciones históricas que la dispersión de las lecturas sigue una distribución normal $\mathcal{N}(\mu, \sigma^2)$ con desviación estándar conocida $\sigma = 3\text{ picosegundos}$.
	\begin{parts}
		\part Calcule el tamaño de muestra $n$ que debe registrarse para garantizar que la media muestral $\overline{X}$ no difiera de $\mu$ en más de $0.001\text{ picosegundos}$ con un nivel de confianza del $95\%$.
		\part Explique cómo se ve afectado el tamaño muestral si se exige duplicar la precisión (reducir el error a la mitad, $E = 0.0005\text{ ps}$) manteniendo el mismo nivel de confianza.
	\end{parts}

	\begin{solution}
		\textbf{(a) Cálculo del tamaño muestral para error $E = 0.001\text{ ps}$:}
		Para una población normal con $\sigma = 3$ y nivel de confianza del $95\%$ ($\alpha = 0.05$), el cuantil es $z_{0.975} = 1.96$.
		La semiamplitud o margen de error del intervalo de confianza para la media es:
		\[
			E = z_{1 - \alpha/2} \frac{\sigma}{\sqrt{n}}.
		\]
		Despejando analíticamente el tamaño muestral $n$:
		\[
			\sqrt{n} = \frac{z_{1 - \alpha/2} \cdot \sigma}{E} \implies n = \left( \frac{z_{1 - \alpha/2} \cdot \sigma}{E} \right)^2.
		\]
		Sustituyendo los valores del problema:
		\[
			n = \left( \frac{1.96 \cdot 3}{0.001} \right)^2 = \left( \frac{5.88}{0.001} \right)^2 = (5880)^2 = 34\,574\,400.
		\]
		Si se emplea el cuantil de alta precisión $z_{0.975} \approx 1.959964$:
		\[
			n = \left( \frac{1.959964 \cdot 3}{0.001} \right)^2 \approx 34\,573\,130\text{ observaciones}.
		\]
		Por tanto, se requiere un tamaño de muestra de aproximadamente \textbf{$34.57\text{ millones de lecturas}$}.

		\textbf{(b) Impacto de duplicar la precisión:}
		Observemos la relación funcional entre $n$ y el margen de error $E$:
		\[
			n \propto \frac{1}{E^2}.
		\]
		Si se reduce el error a la mitad ($E' = E / 2$):
		\[
			n' = \left( \frac{z \sigma}{E/2} \right)^2 = 4 \left( \frac{z \sigma}{E} \right)^2 = 4n.
		\]
		\textbf{Conclusión:} Debido a la dependencia cuadrática inversa con el error, duplicar la precisión en la estimación de la media \textbf{cuadruplica el tamaño muestral necesario}, exigiendo aproximadamente $138.3$ millones de observaciones.
	\end{solution}

\end{questions}

\vfill
\begin{flushright}\bfseries
	Lima, 12 de octubre de 2026
\end{flushright}

\end{document}
"""

with open("/home/carlosal1015/Documents/finite-volume-hyperbolic-problems/inferential/2026-2/others/pd3.tex", "w", encoding="utf-8") as f:
    f.write(content)

print("pd3.tex generado exitosamente.")
