30. 출제의도 : 합성함수의 미분법을 이용하여 삼각함수를 포함한 합성함수의 극대가 되는 점을 구할 수 있는가?

정답풀이 :
먼저 조건 (가)를 이용하여 $a$, $b$의 관계를 구하자.
$f(0)=\sin b=0$이므로 $b=k\pi$ ($k$는 정수)이다. ⋯⋯ ㉠
$f(2\pi)=\sin(2\pi a+b)$이므로 조건 (가)에서
$$\sin(2\pi a+b)=2\pi a+b$$
이다.
$y\ne0$이면 $|\sin y|<|y|$이므로 $\sin y=y$를 만족시키는 실수 $y$는 $0$뿐이다.
따라서 $2\pi a+b=0$, 즉 $b=-2\pi a$이다.
$1\le a\le2$에서 $-4\pi\le b\le-2\pi$이므로 ㉠에 의하여 $b$는 $-2\pi$, $-3\pi$, $-4\pi$ 중 하나이고, 각각 $a=1$, $\dfrac{3}{2}$, $2$이다.

다음으로 조건 (나)를 이용하여 $a$의 값을 정하자.
합성함수의 미분법에 의하여
$$f'(x)=(a+\cos x)\cos(ax+b+\sin x)$$
이다.
(i) $a=1$, $b=-2\pi$일 때,
  $f(x)=\sin(x+\sin x)$이므로 $f(x+2\pi)=f(x)$이고, $f'(2\pi)=f'(0)$이다.
  $2\pi<4\pi$이므로 조건 (나)를 만족시키지 않는다.
(ii) $a=2$, $b=-4\pi$일 때,
  $f(x)=\sin(2x+\sin x)$이므로 $f(x+2\pi)=f(x)$이고, $f'(2\pi)=f'(0)$이다.
  따라서 조건 (나)를 만족시키지 않는다.
(iii) $a=\dfrac{3}{2}$, $b=-3\pi$일 때,
  $$f(x)=\sin\left(\frac{3}{2}x-3\pi+\sin x\right)=-\sin\left(\frac{3}{2}x+\sin x\right)$$
  $$f'(x)=-\left(\frac{3}{2}+\cos x\right)\cos\left(\frac{3}{2}x+\sin x\right)$$
  이므로 $f'(0)=-\dfrac{5}{2}$이다.
  $f'(t)=-\dfrac{5}{2}$이려면 $\left(\dfrac{3}{2}+\cos t\right)\cos\left(\dfrac{3}{2}t+\sin t\right)=\dfrac{5}{2}$이어야 한다.
  $\dfrac{3}{2}+\cos t\le\dfrac{5}{2}$, $\cos\left(\dfrac{3}{2}t+\sin t\right)\le1$이므로 $\cos t=1$이고 $\cos\left(\dfrac{3}{2}t+\sin t\right)=1$이어야 한다.
  $\cos t=1$에서 $t=2j\pi$ ($j$는 자연수)이고, 이때 $\cos\left(\dfrac{3}{2}t+\sin t\right)=\cos3j\pi=1$이려면 $j$가 짝수이어야 한다.
  따라서 $f'(0)=f'(t)$인 양수 $t$의 최솟값은 $4\pi$이고, 조건 (나)를 만족시킨다.
(i), (ii), (iii)에서 $a=\dfrac{3}{2}$, $b=-3\pi$이다.

이제 열린구간 $(0,\ 4\pi)$에서 $f(x)$가 극대인 $x$의 값을 구하자.
$u(x)=\dfrac{3}{2}x+\sin x$라 하면 $u'(x)=\dfrac{3}{2}+\cos x>0$이므로 $u(x)$는 증가하고, $u(0)=0$, $u(4\pi)=6\pi$이다.
$f(x)=-\sin u(x)$, $f'(x)=-u'(x)\cos u(x)$이고 $u'(x)>0$이므로 $f'(x)$의 부호는 $-\cos u(x)$의 부호와 같다.
$f(x)$가 극대이려면 $f'(x)$의 부호가 양에서 음으로 바뀌어야 하므로 $\cos u$의 부호가 음에서 양으로 바뀌어야 한다.
$0<u<6\pi$에서 이를 만족시키는 $u$의 값은
$$u=\frac{3}{2}\pi,\ \frac{7}{2}\pi,\ \frac{11}{2}\pi$$
이고, $u(x)$가 증가하므로 각 값에 대응하는 $x$의 값이 하나씩 존재한다.
따라서 $n=3$이다.
$\alpha_1$은 $u(\alpha_1)=\dfrac{3}{2}\pi$를 만족시키고, $u(\pi)=\dfrac{3}{2}\pi+\sin\pi=\dfrac{3}{2}\pi$이므로 $\alpha_1=\pi$이다.
그러므로
$$n\alpha_1-ab=3\pi-\frac{3}{2}\times(-3\pi)=\frac{15}{2}\pi$$
이고, $p=2$, $q=15$이다.
따라서
$$p+q=2+15=17$$

정답 17
