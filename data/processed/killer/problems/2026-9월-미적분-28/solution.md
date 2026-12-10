28. 출제의도 : 합성함수의 미분법과 삼각함수의 그래프를 이용하여 함수를 구하고 미분계수를 구할 수 있는가?

정답풀이 :
모든 실수 $x$에서 $\tan g(x)$가 정의되므로 $g(x)\ne\dfrac{\pi}{2}+n\pi$ ($n$은 정수)이다.
$g(x)$는 연속함수이므로 $g(x)$의 값은 한 열린구간 $\left(\dfrac{\pi}{2}+(n-1)\pi,\ \dfrac{\pi}{2}+n\pi\right)$ 안에만 있다.
조건 (나)에서 $\lim_{x\to\infty}g(x)=\dfrac{3\pi}{2}$이므로 이 구간은 $\left(\dfrac{\pi}{2},\ \dfrac{3\pi}{2}\right)$ 또는 $\left(\dfrac{3\pi}{2},\ \dfrac{5\pi}{2}\right)$이어야 한다.
또한 $\sin g(\pi)=0$이므로 각 경우 $g(\pi)=\pi$ 또는 $g(\pi)=2\pi$이고, $\tan g(\pi)=0$이다.

주어진 등식의 양변을 $x$에 대하여 미분하면
$f'(x)=g'(x)-\sec^2g(x)\times g'(x)=-g'(x)\tan^2g(x)$ ⋯⋯ ㉠
$x=\pi$를 대입하면 $\tan g(\pi)=0$이므로 $f'(\pi)=0$이다.
조건 (가)에서 $f''(\pi)=0$이고 $f(x)$는 삼차함수이므로
$f(x)=k(x-\pi)^3+f(\pi)$ ($k\ne0$)
로 놓을 수 있다.
이때 $f(\pi)=g(\pi)-\tan g(\pi)=g(\pi)$이다.

$g(\pi)$의 값에 따라 다음과 같이 경우를 나눌 수 있다.
(i) $g(\pi)=\pi$일 때,
  $f(0)=-k\pi^3+\pi=0$에서 $k=\dfrac{1}{\pi^2}>0$이므로 $x\to\infty$일 때 $f(x)\to\infty$이다.
  이때 $\tan g(x)=g(x)-f(x)$에서 $\dfrac{\pi}{2}<g(x)<\dfrac{3\pi}{2}$이므로 $\tan g(x)\to-\infty$이어야 한다.
  그런데 $g(x)\to\dfrac{3\pi}{2}$이면 $\dfrac{\pi}{2}<g(x)<\dfrac{3\pi}{2}$에서 $\tan g(x)\to\infty$이므로 모순이다.
(ii) $g(\pi)=2\pi$일 때,
  $f(0)=-k\pi^3+2\pi=0$에서 $k=\dfrac{2}{\pi^2}>0$이므로 $x\to\infty$일 때 $f(x)\to\infty$이고 $\tan g(x)\to-\infty$이어야 한다.
  $\dfrac{3\pi}{2}<g(x)<\dfrac{5\pi}{2}$이고 $g(x)\to\dfrac{3\pi}{2}$이면 $\tan g(x)\to-\infty$이므로 조건을 만족시킨다.
(i), (ii)에서
$f(x)=\dfrac{2}{\pi^2}(x-\pi)^3+2\pi$
이고, $g(x)$의 값은 열린구간 $\left(\dfrac{3\pi}{2},\ \dfrac{5\pi}{2}\right)$에 있다.

$g(0)=\beta$라 하면 $f(0)=0$에서
$\beta-\tan\beta=0$, 즉 $\tan\beta=\beta$
이고, $\beta\ne2\pi$이다.
$f'(x)=\dfrac{6}{\pi^2}(x-\pi)^2$이므로 $f'(0)=6$이다.
㉠에 $x=0$을 대입하면
$6=-g'(0)\tan^2\beta=-g'(0)\beta^2$
따라서 $g'(0)\times\{g(0)\}^2=-6$

정답 ②
