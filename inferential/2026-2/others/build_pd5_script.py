#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script que ensambla rigurosamente el archivo pd5.tex con:
- Bloque 1: Hipótesis sobre la Varianza Poblacional sigma^2 (Preguntas 1 a 7)
- Bloque 2: Hipótesis sobre la Diferencia de Medias Poblacionales mu1 - mu2 (Preguntas 8 a 14)
- Bloque 3: Hipótesis sobre la Razón de Varianzas sigma1^2 / sigma2^2 y Procedimientos en Dos Etapas (Preguntas 15 a 21)
- Cuadro sinóptico final.
"""

def generate_tex():
    p1 = r"""	% =========================================================================
	% BLOQUE 1: CONTRASTES DE HIPÓTESIS PARA LA VARIANZA POBLACIONAL (\sigma^2)
	% =========================================================================

	\question % Ejercicio 1: Esperanza de vida al nacer (Bilateral)
	En un estudio demográfico sobre la longevidad en una región andina, se postula que la varianza de la esperanza de vida al nacer es $\sigma^2 = 49\text{ a\~{n}os}^2$ ($\sigma = 7.0\text{ a\~{n}os}$). Para contrastar si la dispersión poblacional se mantiene en dicho valor, se selecciona una muestra aleatoria de $n = 16$ individuos recién registrados, arrojando una cuasidesviación típica muestral de $s = 9.0\text{ a\~{n}os}$ ($s^2 = 81.0\text{ a\~{n}os}^2$). Asumiendo que la variable sigue una distribución normal:
	\begin{parts}
		\part Formular las hipótesis nula y alternativa para un contraste bilateral.
		\part Establecer la región crítica y los puntos críticos para un nivel de significación de $\alpha = 0.05$.
		\part Calcular el estadístico de prueba observado $\chi^2_{\text{obs}}$ y el correspondiente $p$-valor.
		\part Construir el intervalo de confianza del $95\%$ para $\sigma^2$ y emitir la decisión estadística formal.
	\end{parts}

	\begin{solution}
		\begin{parts}
			\part Se desea contrastar la estabilidad de la varianza poblacional:
			\[
				H_0: \sigma^2 = 49 \quad \text{vs.} \quad H_1: \sigma^2 \ne 49 \quad (\text{contraste bilateral}).
			\]

			\part Bajo el supuesto de normalidad y la validez de $H_0$, el estadístico de prueba es:
			\[
				\chi^2 = \frac{(n-1)S^2}{\sigma_0^2} \sim \chi^2_{n-1} = \chi^2_{15}.
			\]
			Para un nivel de significación $\alpha = 0.05$, los cuantiles críticos de la distribución Chi-cuadrado con $15$ grados de libertad son:
			\[
				\chi^2_{0.025;\, 15} \approx 6.2621, \qquad \chi^2_{0.975;\, 15} \approx 27.4884.
			\]
			Por tanto, la región de rechazo está conformada por:
			\[
				\mathcal{R}_{\text{rechazo}} = [0,\, 6.2621) \cup (27.4884,\, \infty).
			\]

			\part Evaluando con los datos muestrales $n = 16$, $s^2 = 81.0$ y $\sigma_0^2 = 49.0$:
			\[
				\chi^2_{\text{obs}} = \frac{15 \cdot 81.0}{49.0} = \frac{1215.0}{49.0} \approx 24.7959.
			\]
			Dado que $\chi^2_{\text{obs}} = 24.7959 > 15$, la cola superior tiene probabilidad $P(\chi^2_{15} \ge 24.7959) \approx 0.05275$. El $p$-valor bilateral correspondiente es:
			\[
				p\text{-valor} = 2 \cdot P(\chi^2_{15} \ge 24.7959) \approx 2 \cdot 0.05275 \approx 0.1055.
			\]

			\part El intervalo de confianza bilateral del $95\%$ para la varianza $\sigma^2$ es:
			\[
				\mathrm{IC}_{0.95}(\sigma^2) = \left[ \frac{(n-1)s^2}{\chi^2_{0.975;\, 15}},\, \frac{(n-1)s^2}{\chi^2_{0.025;\, 15}} \right] = \left[ \frac{1215.0}{27.4884},\, \frac{1215.0}{6.2621} \right] \approx [44.2005,\, 194.0244].
			\]
			Como $\chi^2_{\text{obs}} = 24.7959 \in [6.2621,\, 27.4884]$ (o bien, $p\text{-valor} = 0.1055 > 0.05$ y $\sigma_0^2 = 49 \in [44.20,\, 194.02]$), no se rechaza la hipótesis nula $H_0$. No se dispone de evidencia estadística suficiente para afirmar que la varianza difiera de $49\text{ a\~{n}os}^2$.
		\end{parts}

		\begin{center}
			\includegraphics[width=0.65\textwidth]{pd5_assets/fig_p1.pdf}
		\end{center}
		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd5_assets/p1.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd5_assets/p1.txt}
	\end{solution}
"""

    p2 = r"""	\question % Ejercicio 2: Temperatura de reactor químico (Unilateral derecho)
	Las especificaciones técnicas de seguridad en un reactor químico industrial exigen que la varianza de la temperatura no supere el valor límite $\sigma_0^2 = 4.0\text{ }(^\circ\text{C})^2$. Durante un período de monitoreo preventivo, una muestra aleatoria de $n = 25$ mediciones independientes arrojó una cuasidesviación típica muestral de $s = 2.8^\circ\text{C}$ ($s^2 = 7.84$). Asumiendo distribución normal:
	\begin{parts}
		\part Formular el contraste para verificar si el reactor opera fuera del rango admisible de dispersión térmica.
		\part Determinar el cuantil crítico y la regla de decisión con un nivel de significación $\alpha = 0.05$.
		\part Calcular el estadístico observado $\chi^2_{\text{obs}}$, el $p$-valor y emitir la conclusión técnica respectiva.
	\end{parts}

	\begin{solution}
		\begin{parts}
			\part Para comprobar si el sistema se encuentra en estado de alarma por variabilidad excesiva, se plantea:
			\[
				H_0: \sigma^2 \le 4.0 \quad \text{vs.} \quad H_1: \sigma^2 > 4.0 \quad (\text{contraste unilateral derecho}).
			\]

			\part Bajo $H_0$, la variable pivotal $\chi^2 = \frac{(n-1)S^2}{\sigma_0^2} \sim \chi^2_{24}$. Para $\alpha = 0.05$, el valor crítico superior es:
			\[
				\chi^2_{0.95;\, 24} \approx 36.4150.
			\]
			La regla de decisión estipula rechazar $H_0$ si $\chi^2_{\text{obs}} > 36.4150$.

			\part Reemplazando los datos muestrales $n = 25$, $s^2 = 7.84$ y $\sigma_0^2 = 4.0$:
			\[
				\chi^2_{\text{obs}} = \frac{(25 - 1) \cdot 7.84}{4.0} = \frac{24 \cdot 7.84}{4.0} = 6 \cdot 7.84 = 47.04.
			\]
			El $p$-valor del contraste unilateral derecho es:
			\[
				p\text{-valor} = P(\chi^2_{24} \ge 47.04) \approx 0.0033.
			\]
			Como $\chi^2_{\text{obs}} = 47.04 > 36.4150$ y $p\text{-valor} = 0.0033 < 0.05$, se rechaza la hipótesis nula $H_0$ con un nivel de significación del $5\%$. Se concluye que la variabilidad térmica del reactor excede el umbral de seguridad, requiriendo intervención técnica inmediata.
		\end{parts}

		\begin{center}
			\includegraphics[width=0.65\textwidth]{pd5_assets/fig_p2.pdf}
		\end{center}
		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd5_assets/p2.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd5_assets/p2.txt}
	\end{solution}
"""

    p3 = r"""	\question % Ejercicio 3: Básculas de precisión en laboratorio (Muestra moderadamente grande n=100)
	Un laboratorio de metrología calibra básculas de alta precisión para las cuales el fabricante garantiza una varianza de error de medición $\sigma^2 \le 25.0\text{ mg}^2$. Se evalúa una muestra aleatoria de $n = 100$ pesadas independientes sobre un patrón de masa certificado, obteniéndose una cuasivarianza muestral de $s^2 = 26.243\text{ mg}^2$. Suponiendo normalidad de los errores de pesada:
	\begin{parts}
		\part Plantear las hipótesis estadísticas para contrastar si el instrumento incumple la especificación del fabricante.
		\part Obtener el valor crítico exacto de la distribución Chi-cuadrado con $99$ grados de libertad para $\alpha = 0.05$.
		\part Calcular el estadístico $\chi^2_{\text{obs}}$, el $p$-valor y resolver el contraste por ambos enfoques.
	\end{parts}

	\begin{solution}
		\begin{parts}
			\part Para verificar si la dispersión de las pesadas sobrepasa el límite garantizado:
			\[
				H_0: \sigma^2 \le 25.0 \quad \text{vs.} \quad H_1: \sigma^2 > 25.0 \quad (\text{unilateral derecho}).
			\]

			\part Bajo $H_0$, el estadístico sigue una distribución $\chi^2_{99}$. Para $\alpha = 0.05$, el cuantil crítico superior exacto es:
			\[
				\chi^2_{0.95;\, 99} \approx 123.2252.
			\]
			(Nótese que la aproximación asintótica de Fisher $\sqrt{2\chi^2} \approx \sqrt{2(99)-1} + z_{0.95} = \sqrt{197} + 1.6449 \approx 15.6806 \implies \chi^2 \approx 122.94$ concuerda estrechamente con el valor exacto).

			\part Evaluando con $n = 100$, $s^2 = 26.243$ y $\sigma_0^2 = 25.0$:
			\[
				\chi^2_{\text{obs}} = \frac{99 \cdot 26.243}{25.0} \approx \frac{2598.057}{25.0} \approx 103.9223.
			\]
			El $p$-valor unilateral superior es:
			\[
				p\text{-valor} = P(\chi^2_{99} \ge 103.9223) \approx 0.3478.
			\]
			Como $\chi^2_{\text{obs}} = 103.9223 < 123.2252$ y $p\text{-valor} = 0.3478 > 0.05$, no se rechaza la hipótesis nula $H_0$. No existe evidencia suficiente para sostener que la varianza de error de la báscula supere los $25\text{ mg}^2$.
		\end{parts}

		\begin{center}
			\includegraphics[width=0.65\textwidth]{pd5_assets/fig_p3.pdf}
		\end{center}
		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd5_assets/p3.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd5_assets/p3.txt}
	\end{solution}
"""

    p4 = r"""	\question % Ejercicio 4: Mediciones angulares de teodolito (Unilateral con alpha = 0.01)
	En levantamientos topográficos de alta precisión, la varianza de las lecturas angulares horizontales con teodolito no debe exceder de $\sigma_0^2 = 5.0\text{ arcsec}^2$. Un cuerpo de ingenieros realiza $n = 20$ mediciones sobre un vértice geodésico de control, obteniendo una cuasivarianza muestral de $s^2 = 6.0\text{ arcsec}^2$. Suponiendo observaciones normales e independientes:
	\begin{parts}
		\part Formular el contraste unilateral con nivel de exigencia $\alpha = 0.01$.
		\part Hallar la región de rechazo correspondiente a los $19$ grados de libertad.
		\part Calcular $\chi^2_{\text{obs}}$, el $p$-valor y determinar si se debe recalibrar el equipo.
	\end{parts}

	\begin{solution}
		\begin{parts}
			\part Se formula el contraste de control metrológico:
			\[
				H_0: \sigma^2 \le 5.0 \quad \text{vs.} \quad H_1: \sigma^2 > 5.0.
			\]

			\part Bajo la hipótesis nula, el estadístico sigue la distribución $\chi^2_{19}$. Para $\alpha = 0.01$, el cuantil de cola derecha es:
			\[
				\chi^2_{0.99;\, 19} \approx 36.1909.
			\]
			La regla de decisión rechaza $H_0$ si $\chi^2_{\text{obs}} > 36.1909$.

			\part Con $n = 20$, $s^2 = 6.0$ y $\sigma_0^2 = 5.0$:
			\[
				\chi^2_{\text{obs}} = \frac{(20 - 1) \cdot 6.0}{5.0} = \frac{19 \cdot 6.0}{5.0} = 22.80.
			\]
			El $p$-valor asociado es:
			\[
				p\text{-valor} = P(\chi^2_{19} \ge 22.80) \approx 0.2463.
			\]
			Puesto que $\chi^2_{\text{obs}} = 22.80 < 36.1909$ y $p\text{-valor} = 0.2463 \gg 0.01$, no se rechaza $H_0$. Las lecturas son consistentes con la tolerancia exigida y no se requiere recalibrar el teodolito.
		\end{parts}

		\begin{center}
			\includegraphics[width=0.65\textwidth]{pd5_assets/fig_p4.pdf}
		\end{center}
		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd5_assets/p4.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd5_assets/p4.txt}
	\end{solution}
"""

    p5 = r"""	\question % Ejercicio 5: Control de dispersión en embotelladora (Bilateral con desviación estándar)
	Una planta de bebidas opera una línea de envasado automático calibrada para tener una desviación típica nominal en el volumen de llenado de $\sigma_0 = 1.20\text{ ml}$ ($\sigma_0^2 = 1.44\text{ ml}^2$). Tanto un incremento en la dispersión (desperdicio o quejas de clientes) como una reducción inesperada (subllenado o descalibración de caudal) justifican una parada de mantenimiento. En una auditoría se toma una muestra de $n = 18$ botellas, encontrándose $s = 1.70\text{ ml}$ ($s^2 = 2.89\text{ ml}^2$). Asumiendo normalidad:
	\begin{parts}
		\part Formular el contraste bilateral para la varianza $\sigma^2$ con $\alpha = 0.05$.
		\part Calcular los valores críticos de la distribución Chi-cuadrado con $17$ grados de libertad.
		\part Evaluar $\chi^2_{\text{obs}}$, el $p$-valor y dictaminar si procede la calibración de la maquinaria.
	\end{parts}

	\begin{solution}
		\begin{parts}
			\part El contraste bilateral se establece como:
			\[
				H_0: \sigma^2 = 1.44 \quad \text{vs.} \quad H_1: \sigma^2 \ne 1.44.
			\]

			\part Bajo $H_0$, $\chi^2 = \frac{17 S^2}{1.44} \sim \chi^2_{17}$. Para $\alpha = 0.05$, los puntos críticos en colas iguales son:
			\[
				\chi^2_{0.025;\, 17} \approx 7.5642, \qquad \chi^2_{0.975;\, 17} \approx 30.1910.
			\]
			La región de no rechazo es el intervalo $[7.5642,\, 30.1910]$.

			\part Evaluando con la varianza muestral $s^2 = 2.89$:
			\[
				\chi^2_{\text{obs}} = \frac{17 \cdot 2.89}{1.44} = \frac{49.13}{1.44} \approx 34.1181.
			\]
			Dado que $\chi^2_{\text{obs}} = 34.1181 > 17$, la probabilidad de cola superior es $P(\chi^2_{17} \ge 34.1181) \approx 0.0081$. Por tanto, el $p$-valor bilateral es:
			\[
				p\text{-valor} = 2 \cdot 0.0081 \approx 0.0162.
			\]
			Al ser $\chi^2_{\text{obs}} = 34.1181 > 30.1910$ y $p\text{-valor} = 0.0162 < 0.05$, se rechaza $H_0$. Se concluye que la dispersión del proceso difiere significativamente del valor nominal, recomendándose la inmediata calibración de los inyectores.
		\end{parts}

		\begin{center}
			\includegraphics[width=0.65\textwidth]{pd5_assets/fig_p5.pdf}
		\end{center}
		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd5_assets/p5.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd5_assets/p5.txt}
	\end{solution}
"""

    p6 = r"""	\question % Ejercicio 6: Consistencia de hilos sintéticos (Unilateral izquierdo con datos brutos)
	En una fábrica textil se evalúa la resistencia a la tracción (en $\text{kg/mm}^2$) de una nueva formulación de hilo sintético. El proceso convencional posee una varianza de $\sigma_0^2 = 1.0\text{ }(\text{kg/mm}^2)^2$. El departamento de I+D afirma que el nuevo polímero incrementa notablemente la homogeneidad, reduciendo la varianza a menos de $1.0$. Para comprobarlo, se ensayan $10$ probetas, registrando las siguientes resistencias:
	\[
		14.2,\quad 13.8,\quad 14.1,\quad 14.0,\quad 13.9,\quad 14.3,\quad 14.0,\quad 13.7,\quad 14.1,\quad 13.9.
	\]
	\begin{parts}
		\part Verificar la hipótesis de normalidad sobre la muestra mediante el contraste de Shapiro-Wilk.
		\part Formular el contraste unilateral izquierdo para contrastar la mayor consistencia del nuevo hilo con $\alpha = 0.05$.
		\part Calcular la media y la cuasivarianza muestral, el estadístico $\chi^2_{\text{obs}}$, el cuantil crítico y el $p$-valor.
	\end{parts}

	\begin{solution}
		\begin{parts}
			\part Aplicando el test de normalidad de Shapiro-Wilk a los $n = 10$ datos muestrales se obtiene un estadístico $W = 0.9837$ con un $p$-valor de $0.9819 \ge 0.05$. Al ser netamente superior al $5\%$, no se rechaza la hipótesis de normalidad, validando el uso del estadístico Chi-cuadrado.

			\part Para verificar si la nueva formulación reduce la dispersión de resistencia:
			\[
				H_0: \sigma^2 \ge 1.0 \quad \text{vs.} \quad H_1: \sigma^2 < 1.0 \quad (\text{unilateral izquierdo}).
			\]

			\part A partir de los $10$ valores:
			\[
				\sum_{i=1}^{10} x_i = 140.0 \implies \overline{x} = 14.00, \qquad \sum_{i=1}^{10} (x_i - \overline{x})^2 = 0.30 \implies s^2 = \frac{0.30}{9} \approx 0.03333.
			\]
			Bajo $H_0$, $\chi^2 = \frac{9 S^2}{1.0} \sim \chi^2_9$. El cuantil crítico unilateral inferior para $\alpha = 0.05$ es:
			\[
				\chi^2_{0.05;\, 9} \approx 3.3251.
			\]
			El estadístico observado es:
			\[
				\chi^2_{\text{obs}} = \frac{9 \cdot 0.03333}{1.0} = 0.3000.
			\]
			El $p$-valor unilateral inferior es:
			\[
				p\text{-valor} = P(\chi^2_9 \le 0.30) \approx 3.314 \times 10^{-6}.
			\]
			Como $\chi^2_{\text{obs}} = 0.3000 < 3.3251$ y $p\text{-valor} \approx 3.31 \times 10^{-6} \ll 0.05$, se rechaza contundentemente $H_0$. Se concluye que el nuevo hilo sintético posee una variabilidad significativamente inferior a $1.0\text{ }(\text{kg/mm}^2)^2$.
		\end{parts}

		\begin{center}
			\includegraphics[width=0.65\textwidth]{pd5_assets/fig_p6.pdf}
		\end{center}
		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd5_assets/p6.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd5_assets/p6.txt}
	\end{solution}
"""

    p7 = r"""	\question % Ejercicio 7: Curva de potencia y función OC para el test de varianza
	En el problema del reactor químico ($n = 25$, $H_0: \sigma^2 \le 4.0$ vs. $H_1: \sigma^2 > 4.0$, $\alpha = 0.05$), el equipo de aseguramiento de la calidad requiere evaluar la sensibilidad de la regla de decisión ante incrementos específicos en la verdadera varianza de operación $\sigma_1^2 > 4.0$.
	\begin{parts}
		\part Deducir la expresión analítica de la función de potencia $\pi(\sigma^2) = P(\text{Rechazar } H_0 \mid \sigma^2)$ en función de la función de distribución acumulada de la variable Chi-cuadrado.
		\part Calcular analítica y numéricamente la potencia para los valores alternativos $\sigma^2 = 4.0$ (tamaño de la prueba), $\sigma^2 = 6.0$ y $\sigma^2 = 8.0$.
		\part Calcular la probabilidad del error de tipo II ($\beta$) cuando $\sigma^2 = 6.0$ e interpretar la eficacia del contraste.
	\end{parts}

	\begin{solution}
		\begin{parts}
			\part La regla de decisión rechaza $H_0$ cuando $\chi^2_{\text{obs}} = \frac{(n-1)S^2}{\sigma_0^2} > \chi^2_{1-\alpha;\, n-1}$, es decir, cuando:
			\[
				S^2 > \frac{\sigma_0^2 \cdot \chi^2_{1-\alpha;\, n-1}}{n-1}.
			\]
			Si la verdadera varianza poblacional es $\sigma^2$, la variable pivotal legítima es $\frac{(n-1)S^2}{\sigma^2} \sim \chi^2_{n-1}$. Multiplicando la condición de rechazo por $\frac{n-1}{\sigma^2}$:
			\[
				\pi(\sigma^2) = P\left( \frac{(n-1)S^2}{\sigma^2} > \frac{\sigma_0^2}{\sigma^2} \chi^2_{1-\alpha;\, n-1} \right) = 1 - F_{\chi^2_{n-1}}\left( \frac{\sigma_0^2}{\sigma^2} \chi^2_{1-\alpha;\, n-1} \right).
			\]

			\part Con $n = 25$, $n-1 = 24$, $\sigma_0^2 = 4.0$ y $\chi^2_{0.95;\, 24} \approx 36.4150$:
			\begin{itemize}
				\item En $\sigma^2 = 4.0$ (frontera de $H_0$):
				\[
					\pi(4.0) = 1 - F_{\chi^2_{24}}(36.4150) = \alpha = 0.0500.
				\]
				\item En $\sigma^2 = 6.0$:
				\[
					k = \frac{4.0}{6.0} \cdot 36.4150 \approx 24.2767 \implies \pi(6.0) = 1 - F_{\chi^2_{24}}(24.2767) \approx 0.4459.
				\]
				\item En $\sigma^2 = 8.0$:
				\[
					k = \frac{4.0}{8.0} \cdot 36.4150 \approx 18.2075 \implies \pi(8.0) = 1 - F_{\chi^2_{24}}(18.2075) \approx 0.7928.
				\]
			\end{itemize}

			\part Si la verdadera varianza asciende a $\sigma^2 = 6.0$, la probabilidad de no detectar dicha anomalía (error de tipo II) es:
			\[
				\beta(6.0) = 1 - \pi(6.0) = 1 - 0.4459 = 0.5541 \quad (55.41\%).
			\]
			En cambio, si la varianza se duplica ($\sigma^2 = 8.0$), la potencia se eleva hasta el $79.28\%$, reduciendo el riesgo de omisión a $\beta \approx 20.72\%$.
		\end{parts}

		\begin{center}
			\includegraphics[width=0.65\textwidth]{pd5_assets/fig_p7.pdf}
		\end{center}
		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd5_assets/p7.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd5_assets/p7.txt}
	\end{solution}
"""

    p8 = r"""	% =========================================================================
	% BLOQUE 2: CONTRASTES PARA DIFERENCIA DE MEDIAS POBLACIONALES (\mu_1 - \mu_2)
	% =========================================================================

	\question % Ejercicio 8: Resistencia de aceros con varianzas conocidas (Bilateral)
	En una siderúrgica se fabrican dos tipos de aleaciones de acero estructural ($A$ y $B$). A partir de extensos ensayos históricos de control metalúrgico se conoce que las resistencias a la fluencia siguen distribuciones normales con desviaciones típicas conocidas $\sigma_A = 4.0\text{ kg/mm}^2$ y $\sigma_B = 5.0\text{ kg/mm}^2$. Se extraen muestras aleatorias independientes de tamaños $n_A = 20$ y $n_B = 25$, registrándose resistencias medias muestrales de $\overline{x}_A = 29.8\text{ kg/mm}^2$ y $\overline{x}_B = 32.7\text{ kg/mm}^2$.
	\begin{parts}
		\part Formular el contraste bilateral para verificar si ambas aleaciones difieren en su resistencia media.
		\part Determinar la región crítica para $\alpha = 0.05$ indicando el estadístico de prueba correspondiente.
		\part Calcular el estadístico observado $Z_{\text{obs}}$, el $p$-valor y emitir la decisión estadística.
	\end{parts}

	\begin{solution}
		\begin{parts}
			\part El contraste bilateral de homogeneidad de medias se define como:
			\[
				H_0: \mu_A - \mu_B = 0 \quad \text{vs.} \quad H_1: \mu_A - \mu_B \ne 0.
			\]

			\part Al ser las poblaciones normales e independientes con varianzas conocidas, el error estándar exacto es:
			\[
				\sigma_{\overline{X}_A - \overline{X}_B} = \sqrt{\frac{\sigma_A^2}{n_A} + \frac{\sigma_B^2}{n_B}} = \sqrt{\frac{4.0^2}{20} + \frac{5.0^2}{25}} = \sqrt{\frac{16}{20} + \frac{25}{25}} = \sqrt{0.80 + 1.00} = \sqrt{1.80} \approx 1.3416.
			\]
			Bajo $H_0$, la variable $Z = \frac{(\overline{X}_A - \overline{X}_B) - 0}{\sigma_{\overline{X}_A - \overline{X}_B}} \sim \mathcal{N}(0, 1)$. Para $\alpha = 0.05$, los valores críticos son $z_{\pm 0.025} = \pm 1.95996 \approx \pm 1.96$. La región de rechazo es:
			\[
				\mathcal{R}_{\text{rechazo}} = (-\infty,\, -1.96) \cup (1.96,\, \infty).
			\]

			\part Evaluando la diferencia de medias observada $\overline{x}_A - \overline{x}_B = 29.8 - 32.7 = -2.9\text{ kg/mm}^2$:
			\[
				Z_{\text{obs}} = \frac{-2.9 - 0}{1.3416} \approx -2.1615.
			\]
			El $p$-valor bilateral es:
			\[
				p\text{-valor} = 2 \cdot \Phi(-2.1615) \approx 2 \cdot 0.01533 \approx 0.0307.
			\]
			Puesto que $|Z_{\text{obs}}| = 2.1615 > 1.96$ y $p\text{-valor} = 0.0307 < 0.05$, se rechaza la hipótesis nula $H_0$. Se concluye con un $5\%$ de significación que existe una diferencia estadísticamente significativa entre las resistencias medias de ambas aleaciones, siendo la aleación $B$ superior.
		\end{parts}

		\begin{center}
			\includegraphics[width=0.65\textwidth]{pd5_assets/fig_p8.pdf}
		\end{center}
		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd5_assets/p8.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd5_assets/p8.txt}
	\end{solution}
"""

    p9 = r"""	\question % Ejercicio 9: Resistencia de uniones de espiga en carpintería (Unilateral derecho, varianzas conocidas)
	Se investiga la resistencia a la carga de rotura (en Newtons) de bastidores de madera según el tipo de unión de espiga empleado ($1$: espiga rectangular de bordes redondeados; $2$: espiga estándar). De calibraciones previas del instrumental se conocen las varianzas poblacionales $\sigma_1^2 = 24025\text{ N}^2$ ($\sigma_1 = 155.0\text{ N}$) y $\sigma_2^2 = 19600\text{ N}^2$ ($\sigma_2 = 140.0\text{ N}$). Muestras independientes arrojaron:
	\[
		n_1 = 10, \quad \overline{x}_1 = 1376.4\text{ N}; \qquad n_2 = 9, \quad \overline{x}_2 = 1215.6\text{ N}.
	\]
	\begin{parts}
		\part Formular el contraste para comprobar si el diseño $1$ proporciona una resistencia media significativamente mayor que el diseño $2$.
		\part Determinar el valor crítico y la regla de decisión para $\alpha = 0.05$.
		\part Calcular $Z_{\text{obs}}$, el $p$-valor y concluir en términos del diseño estructural.
	\end{parts}

	\begin{solution}
		\begin{parts}
			\part Para verificar si el primer diseño es superior en resistencia:
			\[
				H_0: \mu_1 - \mu_2 \le 0 \quad \text{vs.} \quad H_1: \mu_1 - \mu_2 > 0 \quad (\text{unilateral derecho}).
			\]

			\part El error estándar con varianzas conocidas es:
			\begin{align*}
				\sigma_{\overline{X}_1 - \overline{X}_2} &= \sqrt{\frac{155.0^2}{10} + \frac{140.0^2}{9}} = \sqrt{\frac{24025}{10} + \frac{19600}{9}} \\
				&= \sqrt{2402.50 + 2177.78} = \sqrt{4580.28} \approx 67.6777\text{ N}.
			\end{align*}
			Bajo $H_0$, $Z \sim \mathcal{N}(0, 1)$. Para $\alpha = 0.05$, el valor crítico de cola derecha es $z_{0.95} \approx 1.6449$. Se rechaza $H_0$ si $Z_{\text{obs}} > 1.6449$.

			\part La diferencia muestral es $\overline{x}_1 - \overline{x}_2 = 1376.4 - 1215.6 = 160.8\text{ N}$. El estadístico observado es:
			\[
				Z_{\text{obs}} = \frac{160.8}{67.6777} \approx 2.3760.
			\]
			El $p$-valor del contraste unilateral es:
			\[
				p\text{-valor} = 1 - \Phi(2.3760) \approx 0.0088.
			\]
			Dado que $Z_{\text{obs}} = 2.3760 > 1.6449$ y $p\text{-valor} = 0.0088 < 0.05$, se rechaza $H_0$. La evidencia muestral confirma que las espigas con bordes redondeados incrementan significativamente la resistencia media del bastidor.
		\end{parts}

		\begin{center}
			\includegraphics[width=0.65\textwidth]{pd5_assets/fig_p9.pdf}
		\end{center}
		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd5_assets/p9.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd5_assets/p9.txt}
	\end{solution}
"""

    p10 = r"""	\question % Ejercicio 10: Retención de hierro en niños (Muestras pequeñas, varianzas iguales desconocidas)
	En un estudio sobre nutrición pediátrica se mide la retención de hierro sérico ($\mu\text{g/dl}$) en dos grupos de niños alimentados con dos formulaciones dietéticas ($A$ y $B$). Se asume normalidad y homocedasticidad ($\sigma_A^2 = \sigma_B^2 = \sigma^2$). Las muestras aleatorias revelan:
	\[
		n_A = 9, \quad \overline{x}_A = 18.9, \quad s_A = 5.9; \qquad n_B = 13, \quad \overline{x}_B = 11.9, \quad s_B = 6.3.
	\]
	\begin{parts}
		\part Formular el contraste bilateral para $\alpha = 0.05$.
		\part Calcular la varianza combinada ponderada $s_p^2$ y los grados de libertad del estadístico $t$ de Student.
		\part Determinar los puntos críticos, calcular $t_{\text{obs}}$, el $p$-valor y concluir.
	\end{parts}

	\begin{solution}
		\begin{parts}
			\part Se formula el contraste bilateral de igualdad de retenciones medias:
			\[
				H_0: \mu_A - \mu_B = 0 \quad \text{vs.} \quad H_1: \mu_A - \mu_B \ne 0.
			\]

			\part Bajo la hipótesis de homocedasticidad, los grados de libertad son $\nu = n_A + n_B - 2 = 9 + 13 - 2 = 20$. La estimación combinada de la varianza muestral es:
			\begin{align*}
				s_p^2 &= \frac{(n_A - 1)s_A^2 + (n_B - 1)s_B^2}{n_A + n_B - 2} = \frac{8 \cdot (5.9)^2 + 12 \cdot (6.3)^2}{20} \\
				&= \frac{8 \cdot 34.81 + 12 \cdot 39.69}{20} = \frac{278.48 + 476.28}{20} = 37.7380,
			\end{align*}
			de donde la desviación estándar combinada es $s_p = \sqrt{37.7380} \approx 6.1431$.
			El error estándar de la diferencia de medias es:
			\begin{align*}
				s_{\overline{X}_A - \overline{X}_B} &= s_p \sqrt{\frac{1}{n_A} + \frac{1}{n_B}} = 6.1431 \sqrt{\frac{1}{9} + \frac{1}{13}} \\
				&= 6.1431 \sqrt{0.1111 + 0.0769} = 6.1431 \cdot 0.4336 \approx 2.6638.
			\end{align*}

			\part Para $\nu = 20$ grados de libertad y $\alpha = 0.05$, los valores críticos de la distribución $t$ de Student son $t_{\pm 0.025;\, 20} = \pm 2.0860$. La diferencia muestral es $\overline{x}_A - \overline{x}_B = 18.9 - 11.9 = 7.0$. El estadístico observado es:
			\[
				t_{\text{obs}} = \frac{7.0 - 0}{2.6638} \approx 2.6278.
			\]
			El $p$-valor bilateral es:
			\[
				p\text{-valor} = 2 \cdot P(t_{20} \ge 2.6278) \approx 0.0161.
			\]
			Como $|t_{\text{obs}}| = 2.6278 > 2.0860$ y $p\text{-valor} = 0.0161 < 0.05$, se rechaza $H_0$. Se concluye que existe una diferencia estadísticamente significativa en la retención media de hierro, siendo mayor con la formulación $A$.
		\end{parts}

		\begin{center}
			\includegraphics[width=0.65\textwidth]{pd5_assets/fig_p10.pdf}
		\end{center}
		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd5_assets/p10.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd5_assets/p10.txt}
	\end{solution}
"""

    p11 = r"""	\question % Ejercicio 11: Aumento de calcio por vitamina D con Delta_0 no nulo (Unilateral derecho, homocedasticidad)
	Se evalúa el incremento en la absorción intestinal de calcio (en mg/g) en pacientes tratados con un suplemento de vitamina D ($A$) respecto a un placebo ($B$). El protocolo clínico exige verificar si la vitamina D incrementa la absorción en más de $\Delta_0 = 2.0\text{ mg/g}$. Se asume homocedasticidad y normalidad. Los datos muestrales de $n_A = n_B = 11$ pacientes arrojaron:
	\[
		\overline{x}_A = 10.95, \quad s_A = 1.25; \qquad \overline{x}_B = 8.24, \quad s_B = 1.39.
	\]
	\begin{parts}
		\part Formular el contraste unilateral con valor umbral $\Delta_0 = 2.0$ para un nivel $\alpha = 0.05$.
		\part Calcular la varianza combinada $s_p^2$, el error estándar y el punto crítico $t_{0.05;\, 20}$.
		\part Calcular $t_{\text{obs}}$, el $p$-valor e indicar si se valida clínicamente la superioridad exigida.
	\end{parts}

	\begin{solution}
		\begin{parts}
			\part El contraste unilateral con umbral no nulo se plantea como:
			\[
				H_0: \mu_A - \mu_B \le 2.0 \quad \text{vs.} \quad H_1: \mu_A - \mu_B > 2.0.
			\]

			\part Con $n_A = n_B = 11$, los grados de libertad son $\nu = 11 + 11 - 2 = 20$. Como los tamaños son iguales:
			\[
				s_p^2 = \frac{s_A^2 + s_B^2}{2} = \frac{1.25^2 + 1.39^2}{2} = \frac{1.5625 + 1.9321}{2} = 1.7473 \implies s_p = \sqrt{1.7473} \approx 1.3219.
			\]
			El error estándar es:
			\[
				s_{\overline{X}_A - \overline{X}_B} = s_p \sqrt{\frac{1}{11} + \frac{1}{11}} = 1.3219 \sqrt{\frac{2}{11}} \approx 1.3219 \cdot 0.4264 \approx 0.5636.
			\]
			Para $\alpha = 0.05$ y $\nu = 20$, el valor crítico unilateral superior es $t_{0.95;\, 20} \approx 1.7247$.

			\part La diferencia muestral observada es $\overline{x}_A - \overline{x}_B = 10.95 - 8.24 = 2.71\text{ mg/g}$. El estadístico observado bajo $H_0$ es:
			\[
				t_{\text{obs}} = \frac{(\overline{x}_A - \overline{x}_B) - \Delta_0}{s_{\overline{X}_A - \overline{X}_B}} = \frac{2.71 - 2.00}{0.5636} = \frac{0.71}{0.5636} \approx 1.2597.
			\]
			El $p$-valor unilateral es:
			\[
				p\text{-valor} = P(t_{20} \ge 1.2597) \approx 0.1111.
			\]
			Como $t_{\text{obs}} = 1.2597 < 1.7247$ y $p\text{-valor} = 0.1111 > 0.05$, no se rechaza la hipótesis nula $H_0$. Aunque la diferencia media observada ($2.71$) superó el valor umbral de $2.0$, dicho exceso no resulta estadísticamente significativo al nivel del $5\%$.
		\end{parts}

		\begin{center}
			\includegraphics[width=0.65\textwidth]{pd5_assets/fig_p11.pdf}
		\end{center}
		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd5_assets/p11.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd5_assets/p11.txt}
	\end{solution}
"""

    p12 = r"""	\question % Ejercicio 12: Duración de baterías para teléfonos móviles (Bilateral, homocedasticidad)
	Un consorcio tecnológico prueba la autonomía media (en horas de uso continuo) de baterías de litio ensambladas bajo dos procesos de fabricación ($A$ y $B$). Se toman muestras aleatorias de $n_A = n_B = 9$ unidades para cada proceso, asumiendo distribuciones normales con varianzas idénticas. Los registros muestrales son:
	\[
		\overline{x}_A = 5.0\text{ h}, \quad s_A = 1.2\text{ h}; \qquad \overline{x}_B = 3.0\text{ h}, \quad s_B = 0.9\text{ h}.
	\]
	\begin{parts}
		\part Plantear el contraste bilateral para comprobar si existe discrepancia en la duración media con $\alpha = 0.05$.
		\part Calcular $s_p$, el error estándar y los valores críticos de la distribución $t_{16}$.
		\part Evaluar $t_{\text{obs}}$, el $p$-valor y emitir el diagnóstico industrial respectivo.
	\end{parts}

	\begin{solution}
		\begin{parts}
			\part Se contrasta la hipótesis de igualdad de autonomía media:
			\[
				H_0: \mu_A - \mu_B = 0 \quad \text{vs.} \quad H_1: \mu_A - \mu_B \ne 0.
			\]

			\part Grados de libertad $\nu = 9 + 9 - 2 = 16$. La varianza combinada es:
			\[
				s_p^2 = \frac{1.2^2 + 0.9^2}{2} = \frac{1.44 + 0.81}{2} = \frac{2.25}{2} = 1.125 \implies s_p = \sqrt{1.125} \approx 1.0607\text{ h}.
			\]
			El error estándar muestral de la diferencia es:
			\[
				s_{\overline{X}_A - \overline{X}_B} = s_p \sqrt{\frac{1}{9} + \frac{1}{9}} = 1.0607 \sqrt{\frac{2}{9}} = 1.0607 \cdot \frac{\sqrt{2}}{3} = 0.5000\text{ h}.
			\]
			Para $\alpha = 0.05$ y $\nu = 16$, los puntos críticos bilaterales son $t_{\pm 0.025;\, 16} = \pm 2.1199$.

			\part La diferencia muestral es $\overline{x}_A - \overline{x}_B = 5.0 - 3.0 = 2.0\text{ h}$. El estadístico observado es:
			\[
				t_{\text{obs}} = \frac{2.0 - 0}{0.5000} = 4.0000.
			\]
			El $p$-valor bilateral correspondiente es:
			\[
				p\text{-valor} = 2 \cdot P(t_{16} \ge 4.00) \approx 1.032 \times 10^{-3} \approx 0.00103.
			\]
			Dado que $|t_{\text{obs}}| = 4.0000 > 2.1199$ y $p\text{-valor} \approx 0.0010 < 0.05$, se rechaza $H_0$. Las baterías del proceso $A$ poseen una autonomía media significativamente superior a las del proceso $B$.
		\end{parts}

		\begin{center}
			\includegraphics[width=0.65\textwidth]{pd5_assets/fig_p12.pdf}
		\end{center}
		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd5_assets/p12.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd5_assets/p12.txt}
	\end{solution}
"""

    p13 = r"""	\question % Ejercicio 13: Recuento de glóbulos blancos con varianzas desiguales (Aproximación de Welch)
	En un ensayo de hematología clínica se mide el recuento de leucocitos por $\text{mm}^3$ en pacientes con dos tipologías de infección vírica ($A$ y $B$). Debido a la naturaleza heterogénea de las afecciones, las varianzas poblacionales son marcadamente desiguales ($\sigma_A^2 \ne \sigma_B^2$). Las muestras aleatorias proporcionan:
	\[
		n_A = 15, \quad \overline{x}_A = 4767, \quad s_A = 3204; \qquad n_B = 10, \quad \overline{x}_B = 7360, \quad s_B = 2415.
	\]
	\begin{parts}
		\part Formular el contraste unilateral izquierdo para comprobar si el grupo $A$ presenta un recuento medio inferior al grupo $B$ con $\alpha = 0.05$.
		\part Calcular los grados de libertad aproximados de Welch-Satterthwaite y el error estándar de la prueba.
		\part Determinar el cuantil crítico de la distribución de Welch, el estadístico observado $t_W$, el $p$-valor y resolver el contraste.
	\end{parts}

	\begin{solution}
		\begin{parts}
			\part Para verificar si la media de glóbulos blancos en $A$ es significativamente menor que en $B$:
			\[
				H_0: \mu_A - \mu_B \ge 0 \quad \text{vs.} \quad H_1: \mu_A - \mu_B < 0 \quad (\text{unilateral izquierdo}).
			\]

			\part Las varianzas muestrales de cada media son:
			\begin{align*}
				v_A &= \frac{s_A^2}{n_A} = \frac{3204^2}{15} = \frac{10265616}{15} = 684374.4, \\
				v_B &= \frac{s_B^2}{n_B} = \frac{2415^2}{10} = \frac{5832225}{10} = 583222.5.
			\end{align*}
			El error estándar no agrupado es:
			\[
				s_{\overline{X}_A - \overline{X}_B} = \sqrt{v_A + v_B} = \sqrt{684374.4 + 583222.5} = \sqrt{1267596.9} \approx 1125.8761.
			\]
			Los grados de libertad según la fórmula de Welch-Satterthwaite son:
			\begin{align*}
				\nu_W &= \frac{(v_A + v_B)^2}{\dfrac{v_A^2}{n_A - 1} + \dfrac{v_B^2}{n_B - 1}} = \frac{(1267596.9)^2}{\dfrac{(684374.4)^2}{14} + \dfrac{(583222.5)^2}{9}} \\
				&= \frac{1.6068 \times 10^{12}}{3.3455 \times 10^{10} + 3.7794 \times 10^{10}} \approx 22.55 \implies \nu \approx 22.55.
			\end{align*}

			\part Para $\nu \approx 22.55$ grados de libertad y $\alpha = 0.05$, el valor crítico unilateral inferior es $t_{0.05;\, 22.55} \approx -1.7153$.
			La diferencia de medias es $\overline{x}_A - \overline{x}_B = 4767 - 7360 = -2593$. El estadístico observado es:
			\[
				t_{W,\,\text{obs}} = \frac{-2593 - 0}{1125.8761} \approx -2.3031.
			\]
			El $p$-valor unilateral izquierdo es:
			\[
				p\text{-valor} = P(t_{22.55} \le -2.3031) \approx 0.0154.
			\]
			Al ser $t_{W,\,\text{obs}} = -2.3031 < -1.7153$ y $p\text{-valor} = 0.0154 < 0.05$, se rechaza $H_0$. Se concluye que el grupo de infección $A$ presenta un recuento leucocitario medio significativamente inferior al grupo $B$.
		\end{parts}

		\begin{center}
			\includegraphics[width=0.65\textwidth]{pd5_assets/fig_p13.pdf}
		\end{center}
		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd5_assets/p13.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd5_assets/p13.txt}
	\end{solution}
"""

    p14 = r"""	\question % Ejercicio 14: Concentración de plomo en sangre según género (Muestras grandes, TLC asintótico)
	En un estudio epidemiológico de toxicología ambiental se evalúa la concentración de plomo en sangre ($\mu\text{g/dl}$) en adultos residentes cerca de un complejo minero. Se recolectaron muestras representativas independientes de $n_1 = 152\text{ varones}$ y $n_2 = 86\text{ mujeres}$. Las estadísticas muestrales arrojaron:
	\[
		\overline{x}_1 = 5.50\text{ }\mu\text{g/dl}, \quad s_1 = 0.30\text{ }\mu\text{g/dl}; \qquad \overline{x}_2 = 3.80\text{ }\mu\text{g/dl}, \quad s_2 = 0.20\text{ }\mu\text{g/dl}.
	\]
	\begin{parts}
		\part Justificar el empleo del estadístico $Z$ asintótico y formular el contraste bilateral con $\alpha = 0.05$.
		\part Calcular el error estándar muestral, el estadístico $Z_{\text{obs}}$ y el $p$-valor.
		\part Construir el intervalo de confianza del $95\%$ para la diferencia de medias $\mu_1 - \mu_2$ y formular la conclusión.
	\end{parts}

	\begin{solution}
		\begin{parts}
			\part Al ser los tamaños muestrales ampliamente superiores a 30 ($n_1 = 152 \ge 30$ y $n_2 = 86 \ge 30$), el Teorema del Límite Central (TLC) y el Teorema de Slutsky garantizan que la distribución de la diferencia de medias converge a la normal estándar independientemente de la distribución madre:
			\[
				Z = \frac{(\overline{X}_1 - \overline{X}_2) - (\mu_1 - \mu_2)}{\sqrt{\frac{S_1^2}{n_1} + \frac{S_2^2}{n_2}}} \xrightarrow{d} \mathcal{N}(0, 1).
			\]
			El contraste bilateral es:
			\[
				H_0: \mu_1 - \mu_2 = 0 \quad \text{vs.} \quad H_1: \mu_1 - \mu_2 \ne 0.
			\]

			\part El error estándar estimado es:
			\begin{align*}
				s_{\overline{X}_1 - \overline{X}_2} &= \sqrt{\frac{0.30^2}{152} + \frac{0.20^2}{86}} = \sqrt{\frac{0.09}{152} + \frac{0.04}{86}} \\
				&= \sqrt{0.0005921 + 0.0004651} = \sqrt{0.0010572} \approx 0.032515\text{ }\mu\text{g/dl}.
			\end{align*}
			La diferencia muestral observada es $\overline{x}_1 - \overline{x}_2 = 5.50 - 3.80 = 1.70\text{ }\mu\text{g/dl}$. El estadístico observado es:
			\[
				Z_{\text{obs}} = \frac{1.70}{0.032515} \approx 52.2837.
			\]
			El $p$-valor asociado es prácticamente nulo ($p\text{-valor} < 10^{-16} \approx 0.0000$).

			\part El intervalo de confianza del $95\%$ para $(\mu_1 - \mu_2)$ es:
			\begin{align*}
				\mathrm{IC}_{0.95}(\mu_1 - \mu_2) &= (\overline{x}_1 - \overline{x}_2) \pm z_{0.975} \cdot s_{\overline{X}_1 - \overline{X}_2} \\
				&= 1.70 \pm 1.95996 \cdot (0.032515) = 1.70 \pm 0.0637 \implies [1.6363,\, 1.7637]\text{ }\mu\text{g/dl}.
			\end{align*}
			Dado que $Z_{\text{obs}} = 52.28 \gg 1.96$ y el cero queda ampliamente fuera del intervalo $[1.6363,\, 1.7637]$, se rechaza taxativamente $H_0$. Los niveles de plomo en sangre en varones son significativamente más elevados que en mujeres en la zona minera evaluada.
		\end{parts}

		\begin{center}
			\includegraphics[width=0.65\textwidth]{pd5_assets/fig_p14.pdf}
		\end{center}
		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd5_assets/p14.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd5_assets/p14.txt}
	\end{solution}
"""

    p15 = r"""	% =========================================================================
	% BLOQUE 3: CONTRASTES DE RAZÓN DE VARIANZAS (\sigma_1^2 / \sigma_2^2) Y ENFOQUE EN DOS ETAPAS
	% =========================================================================

	\question % Ejercicio 15: Homocedasticidad en métodos pedagógicos (Bilateral F)
	Para evaluar la equivalencia en la dispersión de rendimiento entre dos métodos pedagógicos ($1$: aula invertida; $2$: método tradicional), se extraen muestras aleatorias independientes de calificaciones normales con tamaños $n_1 = 20$ y $n_2 = 30$, observándose desviaciones estándar muestrales de $s_1 = 1.20\text{ puntos}$ y $s_2 = 0.90\text{ puntos}$.
	\begin{parts}
		\part Formular el contraste bilateral de homocedasticidad con $\alpha = 0.05$.
		\part Identificar la distribución del estadístico $F$ bajo $H_0$ y calcular los puntos críticos inferior y superior.
		\part Calcular $F_{\text{obs}}$, el $p$-valor y resolver si es lícito asumir varianzas iguales en análisis posteriores.
	\end{parts}

	\begin{solution}
		\begin{parts}
			\part El contraste bilateral para la razón de varianzas poblacionales es:
			\[
				H_0: \frac{\sigma_1^2}{\sigma_2^2} = 1 \quad (\sigma_1^2 = \sigma_2^2) \quad \text{vs.} \quad H_1: \frac{\sigma_1^2}{\sigma_2^2} \ne 1 \quad (\sigma_1^2 \ne \sigma_2^2).
			\]

			\part Bajo el supuesto de independencia y normalidad, el estadístico cociente es:
			\[
				F = \frac{S_1^2 / \sigma_1^2}{S_2^2 / \sigma_2^2} \overset{H_0}{=} \frac{S_1^2}{S_2^2} \sim F_{n_1-1,\, n_2-1} = F_{19,\, 29}.
			\]
			Para un nivel de significación $\alpha = 0.05$, los cuantiles críticos en colas iguales son:
			\[
				F_{0.025;\, 19,\, 29} = \frac{1}{F_{0.975;\, 29,\, 19}} \approx 0.4163, \qquad F_{0.975;\, 19,\, 29} \approx 2.2313.
			\]
			La región de no rechazo es el intervalo $[0.4163,\, 2.2313]$.

			\part Con $s_1^2 = 1.20^2 = 1.44$ y $s_2^2 = 0.90^2 = 0.81$:
			\[
				F_{\text{obs}} = \frac{1.44}{0.81} = \frac{16}{9} \approx 1.7778.
			\]
			Dado que $F_{\text{obs}} = 1.7778 > 1$, la probabilidad de cola superior es $P(F_{19,\, 29} \ge 1.7778) \approx 0.0791$. El $p$-valor bilateral es:
			\[
				p\text{-valor} = 2 \cdot P(F_{19,\, 29} \ge 1.7778) \approx 2 \cdot 0.0791 \approx 0.1582.
			\]
			Puesto que $F_{\text{obs}} = 1.7778 \in [0.4163,\, 2.2313]$ y $p\text{-valor} = 0.1582 > 0.05$, no se rechaza $H_0$. Por consiguiente, resulta plenamente legítimo asumir homocedasticidad ($\sigma_1^2 = \sigma_2^2$) en comparaciones subsecuentes.
		\end{parts}

		\begin{center}
			\includegraphics[width=0.65\textwidth]{pd5_assets/fig_p15.pdf}
		\end{center}
		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd5_assets/p15.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd5_assets/p15.txt}
	\end{solution}
"""

    p16 = r"""	\question % Ejercicio 16: Desgaste de materiales laminados (Bilateral F con alpha = 0.10)
	En un ensayo tribológico de desgaste por fricción se comparan dos tipos de recubrimiento polimérico ($1$ y $2$). Muestras aleatorias de probetas normales arrojaron los siguientes resultados de cuasidesviación típica en pérdida de masa (mg):
	\[
		n_1 = 12, \quad s_1 = 4.0\text{ mg}; \qquad n_2 = 10, \quad s_2 = 5.0\text{ mg}.
	\]
	\begin{parts}
		\part Formular el contraste bilateral para $\alpha = 0.10$.
		\part Determinar los puntos críticos inferior y superior de la distribución $F_{11,\, 9}$.
		\part Calcular el estadístico observado $F_{\text{obs}}$, el $p$-valor y resolver el contraste.
	\end{parts}

	\begin{solution}
		\begin{parts}
			\part Se plantea el contraste de igualdad de varianzas con $\alpha = 0.10$:
			\[
				H_0: \sigma_1^2 = \sigma_2^2 \quad \text{vs.} \quad H_1: \sigma_1^2 \ne \sigma_2^2.
			\]

			\part Grados de libertad del numerador $\nu_1 = 12 - 1 = 11$, grados de libertad del denominador $\nu_2 = 10 - 1 = 9$. Para $\alpha = 0.10$, se buscan los cuantiles al $5\%$ y $95\%$:
			\[
				F_{0.05;\, 11,\, 9} \approx 0.3453, \qquad F_{0.95;\, 11,\, 9} \approx 3.1025.
			\]
			La regla de decisión establece no rechazar $H_0$ si $F_{\text{obs}} \in [0.3453,\, 3.1025]$.

			\part Reemplazando $s_1^2 = 4.0^2 = 16.0$ y $s_2^2 = 5.0^2 = 25.0$:
			\[
				F_{\text{obs}} = \frac{16.0}{25.0} = 0.6400.
			\]
			Dado que $F_{\text{obs}} = 0.6400 < 1$, la probabilidad de cola inferior es $P(F_{11,\, 9} \le 0.64) \approx 0.2393$. El $p$-valor bilateral es:
			\[
				p\text{-valor} = 2 \cdot P(F_{11,\, 9} \le 0.64) \approx 2 \cdot 0.2393 \approx 0.4786.
			\]
			Como $F_{\text{obs}} = 0.6400 \in [0.3453,\, 3.1025]$ y $p\text{-valor} = 0.4786 \gg 0.10$, no se rechaza la hipótesis nula $H_0$. No se observa disparidad significativa en la variabilidad de desgaste de ambos recubrimientos.
		\end{parts}

		\begin{center}
			\includegraphics[width=0.65\textwidth]{pd5_assets/fig_p16.pdf}
		\end{center}
		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd5_assets/p16.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd5_assets/p16.txt}
	\end{solution}
"""

    p17 = r"""	\question % Ejercicio 17: Reducción de variabilidad con fármaco estabilizador (Unilateral izquierdo F)
	Un equipo farmacológico postula que la administración de un nuevo estabilizador cardiovascular ($1$: tratado) reduce notablemente la variabilidad de la frecuencia cardíaca respecto a un grupo control ($2$: no tratado). Se asume que las respuestas en ambos grupos son normales e independientes. Muestras piloto reducidas entregan los siguientes resultados:
	\[
		n_1 = 6, \quad s_1^2 = 0.056; \qquad n_2 = 5, \quad s_2^2 = 0.334.
	\]
	\begin{parts}
		\part Formular el contraste unilateral izquierdo para contrastar la menor variabilidad del grupo tratado con $\alpha = 0.05$.
		\part Calcular el punto crítico inferior de la distribución $F_{5,\, 4}$.
		\part Obtener el estadístico observado $F_{\text{obs}}$, el $p$-valor y dictaminar sobre la eficacia estabilizadora.
	\end{parts}

	\begin{solution}
		\begin{parts}
			\part Para verificar si el tratamiento reduce la dispersión:
			\[
				H_0: \frac{\sigma_1^2}{\sigma_2^2} \ge 1 \quad (\sigma_1^2 \ge \sigma_2^2) \quad \text{vs.} \quad H_1: \frac{\sigma_1^2}{\sigma_2^2} < 1 \quad (\sigma_1^2 < \sigma_2^2).
			\]

			\part Bajo $H_0$, el estadístico $F = \frac{S_1^2}{S_2^2} \sim F_{5,\, 4}$. Para un nivel de significación unilateral $\alpha = 0.05$, el valor crítico inferior es:
			\[
				F_{0.05;\, 5,\, 4} = \frac{1}{F_{0.95;\, 4,\, 5}} = \frac{1}{5.1922} \approx 0.1926.
			\]
			La regla de decisión estipula rechazar $H_0$ si $F_{\text{obs}} < 0.1926$.

			\part Con $s_1^2 = 0.056$ y $s_2^2 = 0.334$:
			\[
				F_{\text{obs}} = \frac{0.056}{0.334} \approx 0.16766.
			\]
			El $p$-valor unilateral inferior correspondiente es:
			\[
				p\text{-valor} = P(F_{5,\, 4} \le 0.16766) \approx 0.0383.
			\]
			Como $F_{\text{obs}} = 0.1677 < 0.1926$ y $p\text{-valor} = 0.0383 < 0.05$, se rechaza la hipótesis nula $H_0$. Se concluye que el estabilizador reduce significativamente la variabilidad fisiológica de la frecuencia cardíaca.
		\end{parts}

		\begin{center}
			\includegraphics[width=0.65\textwidth]{pd5_assets/fig_p17.pdf}
		\end{center}
		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd5_assets/p17.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd5_assets/p17.txt}
	\end{solution}
"""

    p18 = r"""	\question % Ejercicio 18: Inconsistencia entre líneas de producción (Unilateral derecho con alpha = 0.01)
	El gerente de calidad de una planta de ensamblaje sospecha que la Línea 1 presenta una variabilidad sustancialmente mayor que la Línea 2 en el torque de apriete (en $\text{N}\cdot\text{m}$). Se toman muestras normales e independientes de piezas ensambladas por ambas líneas:
	\[
		n_1 = 16, \quad s_1 = 8.4\text{ N}\cdot\text{m}; \qquad n_2 = 21, \quad s_2 = 5.2\text{ N}\cdot\text{m}.
	\]
	\begin{parts}
		\part Formular el contraste unilateral derecho con nivel de exigencia riguroso $\alpha = 0.01$.
		\part Determinar el punto crítico superior para los grados de libertad $\nu_1 = 15$ y $\nu_2 = 20$.
		\part Calcular $F_{\text{obs}}$, el $p$-valor y resolver si la evidencia amerita intervenir la Línea 1 al $1\%$.
	\end{parts}

	\begin{solution}
		\begin{parts}
			\part Para verificar si la Línea 1 exhibe una varianza superior a la Línea 2:
			\[
				H_0: \sigma_1^2 \le \sigma_2^2 \quad \text{vs.} \quad H_1: \sigma_1^2 > \sigma_2^2 \quad (\text{unilateral derecho}).
			\]

			\part Bajo $H_0$, $F = \frac{S_1^2}{S_2^2} \sim F_{15,\, 20}$. Para $\alpha = 0.01$, el cuantil de cola superior es:
			\[
				F_{0.99;\, 15,\, 20} \approx 3.0880.
			\]
			Se rechaza $H_0$ únicamente si $F_{\text{obs}} > 3.0880$.

			\part Evaluando con las cuasivarianzas $s_1^2 = 8.4^2 = 70.56$ y $s_2^2 = 5.2^2 = 27.04$:
			\[
				F_{\text{obs}} = \frac{70.56}{27.04} \approx 2.60947.
			\]
			El $p$-valor unilateral derecho es:
			\[
				p\text{-valor} = P(F_{15,\, 20} \ge 2.60947) \approx 0.0234.
			\]
			Nótese que aunque al $5\%$ el resultado sería significativo ($0.0234 < 0.05$), al nivel prefijado de $\alpha = 0.01$ se tiene $F_{\text{obs}} = 2.6095 < 3.0880$ y $p\text{-valor} = 0.0234 > 0.01$. Por lo tanto, con un nivel de significación del $1\%$, no se rechaza $H_0$. No existe evidencia concluyente al $99\%$ de confianza para ordenar la paralización de la Línea 1.
		\end{parts}

		\begin{center}
			\includegraphics[width=0.65\textwidth]{pd5_assets/fig_p18.pdf}
		\end{center}
		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd5_assets/p18.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd5_assets/p18.txt}
	\end{solution}
"""

    p19 = r"""	\question % Ejercicio 19: Precisión de espectrofotómetros con datos brutos y test de normalidad
	Se evalúa la precisión analítica de dos espectrofotómetros de laboratorio ($A$ y $B$) mediante la cuantificación repetida de una solución estándar con concentración nominal de $20.0\text{ ppm}$. Se obtuvieron las siguientes lecturas independientes:
	\begin{align*}
		\text{Instrumento } A: & \quad 20.1,\quad 20.3,\quad 19.8,\quad 20.4,\quad 20.2,\quad 19.9,\quad 20.0,\quad 20.5 \quad (n_A = 8) \\
		\text{Instrumento } B: & \quad 20.0,\quad 20.1,\quad 20.2,\quad 20.0,\quad 20.1,\quad 20.2,\quad 19.9,\quad 20.1 \quad (n_B = 8)
	\end{align*}
	\begin{parts}
		\part Comprobar la hipótesis de normalidad de cada muestra mediante el test de Shapiro-Wilk.
		\part Formular el contraste bilateral para verificar si ambos aparatos difieren en precisión con $\alpha = 0.05$.
		\part Calcular las cuasivarianzas $s_A^2$ y $s_B^2$, los puntos críticos $F_{0.025;\, 7,\, 7}$ y $F_{0.975;\, 7,\, 7}$, el estadístico $F_{\text{obs}}$ y el $p$-valor.
	\end{parts}

	\begin{solution}
		\begin{parts}
			\part Aplicando el test de Shapiro-Wilk a cada serie:
			\begin{itemize}
				\item Instrumento $A$: $W_A \approx 0.9704$, con $p\text{-valor} \approx 0.9332 \ge 0.05$.
				\item Instrumento $B$: $W_B \approx 0.9084$, con $p\text{-valor} \approx 0.4082 \ge 0.05$.
			\end{itemize}
			Al superar holgadamente el umbral del $5\%$, se valida la normalidad en ambos grupos.

			\part Se formula el contraste bilateral de igualdad de precisiones (varianzas):
			\[
				H_0: \sigma_A^2 = \sigma_B^2 \quad \text{vs.} \quad H_1: \sigma_A^2 \ne \sigma_B^2.
			\]

			\part A partir de los $8$ datos de cada muestra:
			\[
				\overline{x}_A = 20.15, \quad s_A^2 = \frac{0.42}{7} = 0.0600; \qquad \overline{x}_B = 20.075, \quad s_B^2 = \frac{0.075}{7} \approx 0.010714.
			\]
			Grados de libertad $\nu_1 = \nu_2 = 7$. Para $\alpha = 0.05$, los valores críticos de la distribución $F_{7,\, 7}$ son:
			\[
				F_{0.025;\, 7,\, 7} \approx 0.2002, \qquad F_{0.975;\, 7,\, 7} \approx 4.9949.
			\]
			El estadístico observado es:
			\[
				F_{\text{obs}} = \frac{s_A^2}{s_B^2} = \frac{0.0600}{0.010714} = 5.6000.
			\]
			El $p$-valor bilateral correspondiente es:
			\[
				p\text{-valor} = 2 \cdot P(F_{7,\, 7} \ge 5.60) \approx 2 \cdot 0.01844 \approx 0.0369.
			\]
			Dado que $F_{\text{obs}} = 5.6000 > 4.9949$ y $p\text{-valor} = 0.0369 < 0.05$, se rechaza $H_0$. El espectrofotómetro $B$ resulta significativamente más preciso (posee menor dispersión) que el espectrofotómetro $A$.
		\end{parts}

		\begin{center}
			\includegraphics[width=0.65\textwidth]{pd5_assets/fig_p19.pdf}
		\end{center}
		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd5_assets/p19.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd5_assets/p19.txt}
	\end{solution}
"""

    p20 = r"""	\question % Ejercicio 20: Razón de varianzas con umbral no unitario (\theta_0 = 2)
	En el diseño de sistemas de amortiguación se requiere contrastar si la varianza de rigidez del diseño nuevo ($1$) excede en más del doble a la del diseño de referencia ($2$), esto es, si $\sigma_1^2 > 2\sigma_2^2$ ($\theta_0 = 2.0$). Se evalúan dos muestras independientes normales de tamaños $n_1 = 16$ y $n_2 = 25$, registrándose cuasivarianzas de $s_1^2 = 45.0$ y $s_2^2 = 18.0$.
	\begin{parts}
		\part Deducir el estadístico pivotal para contrastar $H_0: \frac{\sigma_1^2}{\sigma_2^2} \le \theta_0$ vs. $H_1: \frac{\sigma_1^2}{\sigma_2^2} > \theta_0$ bajo normalidad.
		\part Determinar el cuantil crítico de la prueba para $\alpha = 0.05$ con grados de libertad $\nu_1 = 15$ y $\nu_2 = 24$.
		\part Calcular $F_{\text{obs}}$, el $p$-valor y resolver si la variabilidad del diseño $1$ sobrepasa el doble de la del diseño $2$.
	\end{parts}

	\begin{solution}
		\begin{parts}
			\part Dadas dos poblaciones normales e independientes, la variable:
			\[
				F = \frac{S_1^2 / \sigma_1^2}{S_2^2 / \sigma_2^2} = \left( \frac{S_1^2}{S_2^2} \right) \cdot \left( \frac{\sigma_2^2}{\sigma_1^2} \right) \sim F_{n_1-1,\, n_2-1}.
			\]
			Bajo la frontera de la hipótesis nula $H_0$, se cumple que $\frac{\sigma_1^2}{\sigma_2^2} = \theta_0$, por lo que el estadístico de prueba legítimo es:
			\[
				F_{\text{obs}} = \frac{S_1^2 / S_2^2}{\theta_0} \sim F_{n_1-1,\, n_2-1}.
			\]

			\part Los grados de libertad son $\nu_1 = 16 - 1 = 15$ y $\nu_2 = 25 - 1 = 24$. Para $\alpha = 0.05$, el valor crítico unilateral superior es:
			\[
				F_{0.95;\, 15,\, 24} \approx 2.1077.
			\]
			La regla de decisión estipula rechazar $H_0$ si $F_{\text{obs}} > 2.1077$.

			\part La razón muestral directa es $\frac{s_1^2}{s_2^2} = \frac{45.0}{18.0} = 2.50$. Ajustando por el umbral hipotético $\theta_0 = 2.0$:
			\[
				F_{\text{obs}} = \frac{2.50}{2.0} = 1.2500.
			\]
			El $p$-valor unilateral derecho es:
			\[
				p\text{-valor} = P(F_{15,\, 24} \ge 1.2500) \approx 0.3040.
			\]
			Como $F_{\text{obs}} = 1.2500 < 2.1077$ y $p\text{-valor} = 0.3040 > 0.05$, no se rechaza la hipótesis nula $H_0$. No se dispone de evidencia estadística suficiente para afirmar que la varianza del diseño $1$ supere el doble de la del diseño $2$.
		\end{parts}

		\begin{center}
			\includegraphics[width=0.65\textwidth]{pd5_assets/fig_p20.pdf}
		\end{center}
		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd5_assets/p20.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd5_assets/p20.txt}
	\end{solution}
"""

    p21 = r"""	\question % Ejercicio 21: Procedimiento completo en dos etapas (Prueba F previa + Prueba t subsiguiente)
	Un equipo de ingenieros de materiales diseña un experimento comparativo para contrastar la resistencia a la tracción (en MPa) de dos aleaciones metálicas ($1$ y $2$). No se dispone de información histórica sobre las varianzas de ninguno de los procesos. Se ensayan muestras aleatorias independientes de $n_1 = 15$ y $n_2 = 15$ especímenes con resultados:
	\[
		\overline{x}_1 = 112.0\text{ MPa}, \quad s_1 = 12.0\text{ MPa}; \qquad \overline{x}_2 = 120.0\text{ MPa}, \quad s_2 = 18.0\text{ MPa}.
	\]
	Se desea contrastar si existe diferencia significativa en la resistencia media ($\mu_1 \ne \mu_2$) con un nivel global del $5\%$.
	\begin{parts}
		\part \textbf{Etapa 1:} Plantear y resolver el contraste de igualdad de varianzas $\sigma_1^2 = \sigma_2^2$ a un nivel de significación $\alpha_1 = 0.05$, determinando si corresponde emplear el test $t$ agrupado (homocedástico) o el test $t$ de Welch (heterocedástico).
		\part \textbf{Etapa 2:} Formular el contraste para la diferencia de medias $\mu_1 - \mu_2 = 0$ vs. $\mu_1 - \mu_2 \ne 0$ empleando el estadístico seleccionado en la Etapa 1 con $\alpha_2 = 0.05$.
		\part Calcular la región crítica, el estadístico observado, el $p$-valor y emitir la conclusión final sobre las dos aleaciones.
	\end{parts}

	\begin{solution}
		\begin{parts}
			\part \textbf{Etapa 1: Prueba de Homocedasticidad (Fisher).}
			Se contrasta $H_0: \sigma_1^2 = \sigma_2^2$ vs. $H_1: \sigma_1^2 \ne \sigma_2^2$.
			Con $n_1 = n_2 = 15$, los grados de libertad son $\nu_1 = \nu_2 = 14$. Las cuasivarianzas son $s_1^2 = 144.0$ y $s_2^2 = 324.0$.
			Calculando el cociente con la mayor varianza en el numerador para simplificar el análisis:
			\[
				F_{\text{obs}} = \frac{s_2^2}{s_1^2} = \frac{324.0}{144.0} = 2.2500.
			\]
			Para $\alpha_1 = 0.05$, el valor crítico bilateral superior es $F_{0.975;\, 14,\, 14} \approx 2.9786$.
			El $p$-valor bilateral es $p = 2 \cdot P(F_{14,\, 14} \ge 2.25) \approx 0.1413$.
			Como $F_{\text{obs}} = 2.2500 < 2.9786$ y $p = 0.1413 > 0.05$, no se rechaza la hipótesis de homocedasticidad. Por tanto, se asume varianzas iguales y se procede formalmente con la prueba $t$ agrupada ($t$-pooled).

			\part \textbf{Etapa 2: Prueba $t$ Agrupada para la Diferencia de Medias.}
			Se formula el contraste bilateral de medias:
			\[
				H_0: \mu_1 - \mu_2 = 0 \quad \text{vs.} \quad H_1: \mu_1 - \mu_2 \ne 0.
			\]
			Grados de libertad $\nu = n_1 + n_2 - 2 = 15 + 15 - 2 = 28$. Al ser los tamaños iguales:
			\[
				s_p^2 = \frac{s_1^2 + s_2^2}{2} = \frac{144.0 + 324.0}{2} = 234.0 \implies s_p = \sqrt{234.0} \approx 15.2971\text{ MPa}.
			\]
			El error estándar agrupado es:
			\[
				s_{\overline{X}_1 - \overline{X}_2} = s_p \sqrt{\frac{1}{15} + \frac{1}{15}} = 15.2971 \sqrt{\frac{2}{15}} \approx 15.2971 \cdot 0.365148 \approx 5.5857\text{ MPa}.
			\]

			\part Para $\nu = 28$ y $\alpha_2 = 0.05$, los cuantiles críticos bilaterales son $t_{\pm 0.025;\, 28} = \pm 2.0484$.
			La diferencia muestral observada es $\overline{x}_1 - \overline{x}_2 = 112.0 - 120.0 = -8.0\text{ MPa}$. El estadístico observado es:
			\[
				t_{\text{obs}} = \frac{-8.0 - 0}{5.5857} \approx -1.4322.
			\]
			El $p$-valor bilateral correspondiente es:
			\[
				p\text{-valor} = 2 \cdot P(t_{28} \ge 1.4322) \approx 0.1631.
			\]
			Dado que $|t_{\text{obs}}| = 1.4322 < 2.0484$ y $p\text{-valor} = 0.1631 > 0.05$, no se rechaza la hipótesis nula $H_0$. Se concluye con un nivel de significación del $5\%$ que no existe diferencia estadísticamente significativa entre la resistencia media a la tracción de ambas aleaciones.
		\end{parts}

		\begin{center}
			\includegraphics[width=0.65\textwidth]{pd5_assets/fig_p21.pdf}
		\end{center}
		\inputminted[fontsize=\footnotesize,frame=single]{python}{pd5_assets/p21.py}
		\inputminted[fontsize=\footnotesize,frame=single]{text}{pd5_assets/p21.txt}
	\end{solution}
"""

    from generate_pd5_tex import build_pd5
    header, footer = build_pd5()

    with open("pd5.tex", "w", encoding="utf-8") as f:
        f.write(header)
        f.write(p1)
        f.write(p2)
        f.write(p3)
        f.write(p4)
        f.write(p5)
        f.write(p6)
        f.write(p7)
        f.write(p8)
        f.write(p9)
        f.write(p10)
        f.write(p11)
        f.write(p12)
        f.write(p13)
        f.write(p14)
        f.write(p15)
        f.write(p16)
        f.write(p17)
        f.write(p18)
        f.write(p19)
        f.write(p20)
        f.write(p21)
        f.write(footer)

    print("pd5.tex generado exitosamente.")

if __name__ == "__main__":
    generate_tex()
