28. 출제의도 : 도형의 넓이를 삼각함수로 나타내고 삼각함수의 극한을 이용하여 극한값을 구할 수 있는가?

정답풀이 :
점 E는 선분 HC와 선분 DM 위에 있으므로 두 삼각형의 넓이의 차를 계산하기 쉬운 삼각형의 넓이의 차로 바꾸어 보자.
$f(\theta)+(\text{삼각형 CEM의 넓이})=(\text{삼각형 CDM의 넓이})$
$g(\theta)+(\text{삼각형 CEM의 넓이})=(\text{삼각형 CHM의 넓이})$
이므로
$f(\theta)-g(\theta)=(\text{삼각형 CDM의 넓이})-(\text{삼각형 CHM의 넓이})$ ⋯⋯ ㉠
이다.

$\overline{\mathrm{BM}}=\overline{\mathrm{MC}}=1$이다.
직각삼각형 MBH에서
$\overline{\mathrm{MH}}=\sin\theta$, $\overline{\mathrm{BH}}=\cos\theta$
이므로 점 H와 직선 BC 사이의 거리는 $\overline{\mathrm{BH}}\sin\theta=\sin\theta\cos\theta$이다.
따라서
$(\text{삼각형 CHM의 넓이})=\dfrac{1}{2}\times1\times\sin\theta\cos\theta$

삼각형 ABM은 $\overline{\mathrm{BA}}=\overline{\mathrm{BM}}=1$인 이등변삼각형이므로
$\overline{\mathrm{AM}}=2\sin\dfrac{\theta}{2}$
점 A와 직선 BC 사이의 거리는 $\sin\theta$이므로 $\angle\mathrm{AMC}$의 크기를 $\varphi$라 하면
$\sin\varphi=\dfrac{\sin\theta}{\overline{\mathrm{AM}}}=\dfrac{2\sin\dfrac{\theta}{2}\cos\dfrac{\theta}{2}}{2\sin\dfrac{\theta}{2}}=\cos\dfrac{\theta}{2}$
이다. $\overline{\mathrm{MD}}=\overline{\mathrm{MH}}=\sin\theta$이므로
$(\text{삼각형 CDM의 넓이})=\dfrac{1}{2}\times1\times\sin\theta\times\sin\varphi=\dfrac{1}{2}\sin\theta\cos\dfrac{\theta}{2}$
이때 $\overline{\mathrm{MD}}=\sin\theta=2\sin\dfrac{\theta}{2}\cos\dfrac{\theta}{2}<\overline{\mathrm{AM}}$이므로 점 D는 선분 AM 위에 있다.

㉠에 의하여
$f(\theta)-g(\theta)=\dfrac{1}{2}\sin\theta\left(\cos\dfrac{\theta}{2}-\cos\theta\right)$
$=\dfrac{1}{2}\sin\theta\left\{(1-\cos\theta)-\left(1-\cos\dfrac{\theta}{2}\right)\right\}$
이다.
$\lim_{\theta\to0+}\dfrac{1-\cos\theta}{\theta^2}=\lim_{\theta\to0+}\dfrac{\sin^2\theta}{\theta^2(1+\cos\theta)}=\dfrac{1}{2}$
이고, 같은 방법으로
$\lim_{\theta\to0+}\dfrac{1-\cos\dfrac{\theta}{2}}{\theta^2}=\dfrac{1}{4}\times\dfrac{1}{2}=\dfrac{1}{8}$
이므로
$a=\lim_{\theta\to0+}\dfrac{f(\theta)-g(\theta)}{\theta^3}$
$=\dfrac{1}{2}\times\lim_{\theta\to0+}\dfrac{\sin\theta}{\theta}\times\lim_{\theta\to0+}\left\{\dfrac{1-\cos\theta}{\theta^2}-\dfrac{1-\cos\dfrac{\theta}{2}}{\theta^2}\right\}$
$=\dfrac{1}{2}\times1\times\left(\dfrac{1}{2}-\dfrac{1}{8}\right)=\dfrac{3}{16}$
따라서 $80a=80\times\dfrac{3}{16}=15$

정답 15
