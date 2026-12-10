28. 출제의도 : 삼각함수의 극한을 이용하여 도형의 넓이와 길이의 비의 극한값을 구할 수 있는가?

정답풀이 :
반원의 반지름의 길이는 1이다.
$f(\theta)$, $g(\theta)$, $\overline{\mathrm{RH}}$를 모두 $\overline{\mathrm{OR}}$과 $\theta$로 나타내기 위해 먼저 $\overline{\mathrm{OR}}$을 구하자.

호 $\mathrm{PA}$에 대한 중심각이 $\theta$이므로 원주각의 성질에 의하여 $\angle\mathrm{PBA}=\dfrac{\theta}{2}$이다.
삼각형 $\mathrm{ORB}$에서 $\angle\mathrm{ROB}=2\theta$, $\angle\mathrm{RBO}=\dfrac{\theta}{2}$이므로
$\angle\mathrm{ORB}=\pi-\dfrac{5}{2}\theta$
이다.
사인법칙에 의하여
$$\frac{\overline{\mathrm{OR}}}{\sin\frac{\theta}{2}}=\frac{\overline{\mathrm{OB}}}{\sin\left(\pi-\frac{5}{2}\theta\right)},\quad \overline{\mathrm{OR}}=\frac{\sin\frac{\theta}{2}}{\sin\frac{5}{2}\theta}$$
이다.
$$\lim_{\theta\to0+}\overline{\mathrm{OR}}=\lim_{\theta\to0+}\left(\frac{\sin\frac{\theta}{2}}{\frac{\theta}{2}}\times\frac{\frac{5}{2}\theta}{\sin\frac{5}{2}\theta}\times\frac{1}{5}\right)=\frac{1}{5}\ \cdots\cdots ㉠$$

$\angle\mathrm{POR}=\pi-\theta-2\theta=\pi-3\theta$이므로
$$f(\theta)=\frac{1}{2}\times\overline{\mathrm{OP}}\times\overline{\mathrm{OR}}\times\sin(\pi-3\theta)=\frac{1}{2}\,\overline{\mathrm{OR}}\sin3\theta$$
이다.
$g(\theta)$는 부채꼴 $\mathrm{OBQ}$의 넓이에서 삼각형 $\mathrm{ORB}$의 넓이를 뺀 것이므로
$$g(\theta)=\frac{1}{2}\times1^2\times2\theta-\frac{1}{2}\times\overline{\mathrm{OR}}\times1\times\sin2\theta=\theta-\frac{1}{2}\,\overline{\mathrm{OR}}\sin2\theta$$
이다.

삼각형 $\mathrm{OPQ}$는 $\overline{\mathrm{OP}}=\overline{\mathrm{OQ}}=1$인 이등변삼각형이고 $\angle\mathrm{POQ}=\pi-3\theta$이므로
$\angle\mathrm{OQP}=\dfrac{3}{2}\theta$
이다.
점 $\mathrm{R}$는 선분 $\mathrm{OQ}$ 위에 있으므로 직각삼각형 $\mathrm{RHQ}$에서
$$\overline{\mathrm{RH}}=\overline{\mathrm{RQ}}\sin\frac{3}{2}\theta=(1-\overline{\mathrm{OR}})\sin\frac{3}{2}\theta$$
이다.

각 식을 $\theta$로 나누어 극한값을 구하면 ㉠에 의하여
$$\lim_{\theta\to0+}\frac{f(\theta)}{\theta}=\lim_{\theta\to0+}\left(\frac{1}{2}\,\overline{\mathrm{OR}}\times\frac{\sin3\theta}{3\theta}\times3\right)=\frac{1}{2}\times\frac{1}{5}\times3=\frac{3}{10}$$
$$\lim_{\theta\to0+}\frac{g(\theta)}{\theta}=\lim_{\theta\to0+}\left(1-\overline{\mathrm{OR}}\times\frac{\sin2\theta}{2\theta}\right)=1-\frac{1}{5}=\frac{4}{5}$$
$$\lim_{\theta\to0+}\frac{\overline{\mathrm{RH}}}{\theta}=\lim_{\theta\to0+}\left\{(1-\overline{\mathrm{OR}})\times\frac{\sin\frac{3}{2}\theta}{\frac{3}{2}\theta}\times\frac{3}{2}\right\}=\frac{4}{5}\times\frac{3}{2}=\frac{6}{5}$$
이다.

따라서
$$\lim_{\theta\to0+}\frac{f(\theta)+g(\theta)}{\overline{\mathrm{RH}}}=\frac{\frac{3}{10}+\frac{4}{5}}{\frac{6}{5}}=\frac{11}{10}\times\frac{5}{6}=\frac{11}{12}$$
이므로 $p=12$, $q=11$이고
$p+q=23$

정답 23
