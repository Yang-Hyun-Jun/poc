21. 출제의도 : 삼각함수의 주기와 그래프의 대칭성을 이용하여 방정식의 해의 집합 사이의 포함 관계를 만족시키는 조건을 찾을 수 있는가?

정답풀이 :
두 곡선의 교점의 $y$좌표를 $a$라 하면 $1\le f(x)\le 3$이므로 $1\le a\le 3$이다.
따라서 $a\neq 0$이다.
먼저 방정식 $f(x)=a$, 즉 $\sin kx=a-2$의 해를 모두 나타내 보자.
$x=x_0$이 이 방정식의 한 해이면
$\sin\{k(x_0+\frac{2\pi}{k})\}=\sin kx_0$, $\sin\{k(\frac{\pi}{k}-x_0)\}=\sin(\pi-kx_0)=\sin kx_0$
이므로 방정식 $f(x)=a$의 해는
$x=x_0+\dfrac{2n\pi}{k}$ 또는 $x=\dfrac{\pi}{k}-x_0+\dfrac{2n\pi}{k}$ ($n$은 정수) ⋯⋯ ㉠
중 닫힌구간 $[-2\pi,\ 2\pi]$에 속하는 값이다.

주어진 조건을 만족시키려면 두 곡선의 교점의 $x$좌표 $x_0$에 대하여 ㉠의 값이 모두 방정식 $g(x)=a$의 해이어야 한다.
이때 $g(x_0)=3\cos 12x_0=a$이다.
또 $f(0)=2<g(0)=3$, $f\left(\dfrac{\pi}{12}\right)\ge 1>g\left(\dfrac{\pi}{12}\right)=-3$이므로 두 곡선은 열린구간 $\left(0,\ \dfrac{\pi}{12}\right)$에서 반드시 만나고, 이러한 $x_0$이 존재한다.

(i) 평행이동한 해에 대한 조건을 살펴보자.
  $\theta=\dfrac{24\pi}{k}$라 하면 $g\left(x_0+\dfrac{2n\pi}{k}\right)=3\cos(12x_0+n\theta)$이다.
  구간 $[-2\pi,\ 2\pi]$의 길이는 $4\pi$이므로 $k\ge 2$이면 $x_0+\dfrac{2n\pi}{k}$ 꼴의 해 중 연속한 세 값이 이 구간에 속한다.
  이 세 값을 $x_1$, $x_1+\dfrac{2\pi}{k}$, $x_1+\dfrac{4\pi}{k}$라 하고 $\varphi=12x_1$이라 하면
  $\cos\varphi=\cos(\varphi+\theta)=\cos(\varphi+2\theta)=\dfrac{a}{3}$이어야 한다.
  $\theta$가 $2\pi$의 정수배가 아니라고 하자.
  $\cos\varphi=\cos(\varphi+\theta)$에서 $\varphi+\theta=-\varphi+2m\pi$ ($m$은 정수)이어야 하므로 $2\varphi+\theta$는 $2\pi$의 정수배이다.
  같은 방법으로 $\cos(\varphi+\theta)=\cos(\varphi+2\theta)$에서 $2\varphi+3\theta$도 $2\pi$의 정수배이므로 $2\theta$는 $2\pi$의 정수배, 즉 $\theta$는 $\pi$의 홀수배이다.
  그런데 이때 $\cos(\varphi+\theta)=-\cos\varphi$이므로 $\cos\varphi=0$, 즉 $a=0$이 되어 $a\ge 1$에 모순이다.
  따라서 $\theta=\dfrac{24\pi}{k}$는 $2\pi$의 정수배, 즉 $\dfrac{12}{k}$는 자연수이어야 한다.
  $k=1$일 때도 $\dfrac{12}{k}=12$는 자연수이므로 $k$는 $12$의 약수이다.

(ii) 대칭이동한 해에 대한 조건을 살펴보자.
  $k$가 $12$의 약수이면 $\cos\left(12x+\dfrac{24n\pi}{k}\right)=\cos 12x$이므로
  $$g\left(\frac{\pi}{k}-x_0+\frac{2n\pi}{k}\right)=3\cos\left(\frac{12\pi}{k}-12x_0\right)$$
  이고, 이 값이 $a=3\cos 12x_0$이어야 한다.
  이때 $\dfrac{2\pi}{k}\le 2\pi$이므로 $\dfrac{\pi}{k}-x_0+\dfrac{2n\pi}{k}$ 꼴의 해 중 구간 $[-2\pi,\ 2\pi]$에 속하는 값이 존재한다.
  ⓐ $\dfrac{12}{k}$가 홀수일 때, 즉 $k=4$ 또는 $k=12$일 때,
    $3\cos\left(\dfrac{12}{k}\pi-12x_0\right)=-3\cos 12x_0=-a$이므로 $-a=a$에서 $a=0$이 되어 $a\ge 1$에 모순이다.
  ⓑ $\dfrac{12}{k}$가 짝수일 때, 즉 $k=1,\ 2,\ 3,\ 6$일 때,
    $3\cos\left(\dfrac{12}{k}\pi-12x_0\right)=3\cos(-12x_0)=3\cos 12x_0=a$이다.
    또 (i)에서 $g\left(x_0+\dfrac{2n\pi}{k}\right)=g(x_0)=a$이므로 ㉠의 값은 모두 방정식 $g(x)=a$의 해이다.
    즉, 모든 교점의 $y$좌표 $a$에 대하여 $\{x\mid f(x)=a\}\subset\{x\mid g(x)=a\}$가 성립하므로 조건을 만족시킨다.

(i), (ii)에서 조건을 만족시키는 자연수 $k$는 $1,\ 2,\ 3,\ 6$이다.
따라서 구하는 자연수 $k$의 개수는 $4$이다.

정답 ②
