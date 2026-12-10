28. 출제의도 : 삼각함수를 이용하여 도형의 넓이를 나타내고, 삼각함수의 극한을 이용하여 극한값을 구할 수 있는가?

정답풀이 :
$\angle\mathrm{AOC}=\frac{\theta}{3}$, $\angle\mathrm{COB}=\frac{2}{3}\theta$이다.
$\overline{\mathrm{OD}}=d$라 하자.
점 $\mathrm{G}$는 선분 $\mathrm{OC}$ 위에 있고 $\angle\mathrm{ODG}=\frac{\pi}{2}$이므로 직각삼각형 $\mathrm{ODG}$에서
$\overline{\mathrm{DG}}=d\tan\frac{\theta}{3}$
정사각형 $\mathrm{DEFG}$의 한 변의 길이가 $\overline{\mathrm{DG}}$이므로
$f(\theta)=d^2\tan^2\frac{\theta}{3}$

점 $\mathrm{P}$는 점 $\mathrm{D}$에서 선분 $\mathrm{OB}$에 내린 수선의 발이므로 직각삼각형 $\mathrm{ODP}$에서
$\overline{\mathrm{OP}}=d\cos\theta$
점 $\mathrm{Q}$는 선분 $\mathrm{OC}$ 위에 있으므로 $\angle\mathrm{QOP}=\frac{2}{3}\theta$이고, 직각삼각형 $\mathrm{OQP}$에서
$\overline{\mathrm{PQ}}=\overline{\mathrm{OP}}\tan\frac{2}{3}\theta=d\cos\theta\tan\frac{2}{3}\theta$
따라서
$g(\theta)=\frac{1}{2}\times\overline{\mathrm{OP}}\times\overline{\mathrm{PQ}}=\frac{1}{2}d^2\cos^2\theta\tan\frac{2}{3}\theta$

두 넓이 모두 $d^2$을 포함하므로 비를 구하면 $d$가 약분된다.
$\frac{f(\theta)}{\theta\times g(\theta)}=\frac{d^2\tan^2\frac{\theta}{3}}{\frac{1}{2}\theta d^2\cos^2\theta\tan\frac{2}{3}\theta}$
$=\frac{2\tan^2\frac{\theta}{3}}{\theta\cos^2\theta\tan\frac{2}{3}\theta}$
$=\frac{2\times\left(\frac{\tan\frac{\theta}{3}}{\frac{\theta}{3}}\right)^2\times\frac{\theta^2}{9}}{\cos^2\theta\times\frac{\tan\frac{2}{3}\theta}{\frac{2}{3}\theta}\times\frac{2}{3}\theta^2}$
$=\frac{1}{3}\times\frac{\left(\frac{\tan\frac{\theta}{3}}{\frac{\theta}{3}}\right)^2}{\cos^2\theta\times\frac{\tan\frac{2}{3}\theta}{\frac{2}{3}\theta}}$
$\lim_{x\to 0}\frac{\tan x}{x}=1$, $\lim_{\theta\to 0+}\cos\theta=1$이므로
$k=\lim_{\theta\to 0+}\frac{f(\theta)}{\theta\times g(\theta)}=\frac{1}{3}\times\frac{1^2}{1\times 1}=\frac{1}{3}$
따라서
$60k=60\times\frac{1}{3}=20$

정답 20
