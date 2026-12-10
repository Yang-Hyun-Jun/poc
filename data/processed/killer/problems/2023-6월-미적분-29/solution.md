29. 출제의도 : 삼각함수의 극한을 이용하여 도형의 넓이에 대한 극한값을 구할 수 있는가?

정답풀이 :
[그림: 사분원 OAB에서 A는 O의 위쪽, B는 O의 오른쪽에 있다. 호 위의 점 P에서 OA에 내린 수선의 발 H, 선분 HP는 수평이다. A에서 ∠OAP의 이등분선이 HP, OP, OB와 각각 Q, R, S에서 만나고, 삼각형 AQH와 삼각형 PSR가 색칠되어 있다.]
먼저 도형의 각을 $\theta$로 나타내 보자.
삼각형 AHP는 $\angle\mathrm{AHP}=\frac\pi2$인 직각삼각형이므로 $\angle\mathrm{OAP}=\frac\pi2-\theta$이다.
삼각형 OAP는 $\overline{\mathrm{OA}}=\overline{\mathrm{OP}}$인 이등변삼각형이므로 $\angle\mathrm{OPA}=\frac\pi2-\theta$이고 $\angle\mathrm{AOP}=2\theta$이다.
또 $\angle\mathrm{OAS}=\angle\mathrm{PAS}=\frac12\left(\frac\pi2-\theta\right)$이고, 이 값을 $\alpha$라 하자.
$$\alpha=\frac\pi4-\frac\theta2$$

$f(\theta)$를 구해 보자.
$\overline{\mathrm{OH}}=\cos2\theta$이므로 $\overline{\mathrm{AH}}=1-\cos2\theta=2\sin^2\theta$이고, 직각삼각형 AHQ에서 $\overline{\mathrm{HQ}}=\overline{\mathrm{AH}}\tan\alpha$이다.
$$f(\theta)=\frac12\times\overline{\mathrm{AH}}\times\overline{\mathrm{HQ}}=2\sin^4\theta\tan\alpha$$

$g(\theta)$를 구해 보자.
세 점 A, R, S는 한 직선 위에 있으므로 삼각형 PSR의 넓이는 밑변을 RS, 높이를 점 P와 직선 AS 사이의 거리로 하여 구할 수 있다.
삼각형 OAP에서 $\overline{\mathrm{AP}}=2\sin\theta$이므로 점 P와 직선 AS 사이의 거리는
$$\overline{\mathrm{AP}}\sin\alpha=2\sin\theta\sin\alpha$$
직각삼각형 AOS에서 $\overline{\mathrm{AS}}=\frac1{\cos\alpha}$이다.
삼각형 AOR에서 $\angle\mathrm{OAR}=\alpha$, $\angle\mathrm{AOR}=2\theta$이므로 사인법칙에 의하여
$$\frac{\overline{\mathrm{AR}}}{\sin2\theta}=\frac{1}{\sin(\pi-\alpha-2\theta)}$$
$$\overline{\mathrm{AR}}=\frac{\sin2\theta}{\sin(\alpha+2\theta)}$$
따라서
$$g(\theta)=\frac12\left\{\frac1{\cos\alpha}-\frac{\sin2\theta}{\sin(\alpha+2\theta)}\right\}\times2\sin\theta\sin\alpha$$

$\theta\to0+$일 때 $\alpha\to\frac\pi4$이므로
$$\begin{aligned}\frac{\theta^3\times g(\theta)}{f(\theta)}&=\frac{\theta^3\sin\theta\sin\alpha\left\{\frac1{\cos\alpha}-\frac{\sin2\theta}{\sin(\alpha+2\theta)}\right\}}{2\sin^4\theta\tan\alpha}\\&=\frac12\left(\frac{\theta}{\sin\theta}\right)^3\cos\alpha\left\{\frac1{\cos\alpha}-\frac{\sin2\theta}{\sin(\alpha+2\theta)}\right\}\\&=\frac12\left(\frac{\theta}{\sin\theta}\right)^3\left\{1-\frac{\sin2\theta\cos\alpha}{\sin(\alpha+2\theta)}\right\}\end{aligned}$$
이고, $\lim_{\theta\to0+}\frac{\sin2\theta\cos\alpha}{\sin(\alpha+2\theta)}=\frac{0\times\frac{\sqrt2}{2}}{\frac{\sqrt2}{2}}=0$이므로
$$k=\lim_{\theta\to0+}\frac{\theta^3\times g(\theta)}{f(\theta)}=\frac12\times1\times(1-0)=\frac12$$
따라서 $100k=50$

정답 50
