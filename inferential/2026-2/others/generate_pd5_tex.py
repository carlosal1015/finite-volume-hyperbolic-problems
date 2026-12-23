# Generador de pd5.tex con verificación y formato riguroso
import sys

def build_pd5():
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

\noindent\parbox[c]{.18\linewidth}{\includegraphics[width=2.5cm]{logouni}}\hfill
\parbox[c]{.80\linewidth}{\raggedright%
	{\large\textbf{Universidad Nacional de Ingeniería} \par\smallskip}
	{\large\textbf{Facultad de Ciencias} \par\smallskip}
	{\large\textbf{Escuela Profesional de Matemática}\hfill\textbf{Ciclo 2026-II}}
}

\begin{center}\bfseries\large
	Práctica Dirigida N$^{\circ}$5 de Estadística Inferencial (CM 2H2)
\end{center}

\vspace{-0.5cm}

\hrulefill
\vspace{-2.5mm}

\noindent\rule{\linewidth}{0.8mm}

\vspace{0.2cm}

\begin{questions}
"""

    footer = r"""\end{questions}

\section*{Cuadro sinóptico de contrastes de hipótesis para varianzas y dos muestras}

\begin{center}
	\small
	\setlength{\tabcolsep}{3.5pt}
	\renewcommand{\arraystretch}{1.25}
	\begin{tabular}{|>{\raggedright\arraybackslash}p{3.2cm}|>{\centering\arraybackslash}p{2.3cm}|>{\centering\arraybackslash}p{2.2cm}|>{\centering\arraybackslash}p{3.6cm}|>{\raggedright\arraybackslash}p{3.8cm}|}
		\hline
		\textbf{Parámetro de Interés} & \textbf{Supuesto de Varianzas} & \textbf{Tamaños Muestra} & \textbf{Estadístico bajo $H_0$} & \textbf{Distribución de Referencia} \\
		\hline\hline
		Varianza $\sigma^2$ & Población normal $\mathcal{N}(\mu, \sigma^2)$ & $n \ge 2$ & $\chi^2 = \dfrac{(n-1)S^2}{\sigma_0^2}$ & $\chi^2_{n-1}$ de Pearson exacta \\
		\hline
		Dif. medias $\mu_1 - \mu_2$ & Varianzas conocidas $\sigma_1^2, \sigma_2^2$ & Cualquiera ($n_1, n_2 \ge 1$) & $Z = \dfrac{(\overline{X}_1 - \overline{X}_2) - \Delta_0}{\sqrt{\frac{\sigma_1^2}{n_1} + \frac{\sigma_2^2}{n_2}}}$ & $\mathcal{N}(0, 1)$ exacta \\
		\hline
		Dif. medias $\mu_1 - \mu_2$ & Homocedasticidad $\sigma_1^2 = \sigma_2^2$ desconocidas & Pequeñas ($n_1+n_2-2$) & $T = \dfrac{(\overline{X}_1 - \overline{X}_2) - \Delta_0}{S_p \sqrt{\frac{1}{n_1} + \frac{1}{n_2}}}$ & $t_{n_1+n_2-2}$ de Student \\
		\hline
		Dif. medias $\mu_1 - \mu_2$ & Heterocedasticidad $\sigma_1^2 \ne \sigma_2^2$ desconocidas & Pequeñas (Welch) & $T_W = \dfrac{(\overline{X}_1 - \overline{X}_2) - \Delta_0}{\sqrt{\frac{S_1^2}{n_1} + \frac{S_2^2}{n_2}}}$ & $t_{\nu}$ aprox. de Welch-Satterthwaite \\
		\hline
		Dif. medias $\mu_1 - \mu_2$ & Varianzas desconocidas & Grandes ($n_1, n_2 \ge 30$) & $Z \approx \dfrac{(\overline{X}_1 - \overline{X}_2) - \Delta_0}{\sqrt{\frac{S_1^2}{n_1} + \frac{S_2^2}{n_2}}}$ & $\mathcal{N}(0, 1)$ asintótica (TLC) \\
		\hline
		Razón varianzas $\frac{\sigma_1^2}{\sigma_2^2}$ & Poblaciones normales independientes & $n_1, n_2 \ge 2$ & $F = \dfrac{S_1^2 / \sigma_1^2}{S_2^2 / \sigma_2^2} \overset{H_0}{=} \dfrac{S_1^2}{S_2^2}$ & $F_{n_1-1, \, n_2-1}$ de Snedecor-Fisher \\
		\hline
	\end{tabular}
\end{center}

\vfill
\begin{flushright}\bfseries
	Lima, 5 de noviembre de 2026
\end{flushright}

\end{document}
"""
    return header, footer

if __name__ == "__main__":
    h, f = build_pd5()
    print("Header and footer defined successfully.")
