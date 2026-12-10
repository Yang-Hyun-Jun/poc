15. 출제의도 : 삼각함수의 그래프의 대칭성을 이용하여 삼각방정식의 실근에 대한 명제의 참, 거짓을 판단할 수 있는가?

정답풀이 :
주어진 방정식의 실근은
$\sin\dfrac{\pi x}{2}=t$ 또는 $\cos\dfrac{\pi x}{2}=t$
를 만족시키는 실수 $x$이다.
$\theta=\dfrac{\pi x}{2}$라 하면 $0\le x<4$일 때 $0\le\theta<2\pi$이므로
$0\le\theta<2\pi$에서 $\sin\theta=t$ 또는 $\cos\theta=t$를 만족시키는 $\theta$ 중 가장 작은 값과 가장 큰 값을 찾은 뒤 $x=\dfrac{2\theta}{\pi}$로 바꾸면 된다.

[그림: $0\le\theta<2\pi$에서 $y=\sin\theta$와 $y=\cos\theta$의 그래프, 그리고 직선 $y=t$. $t>0$일 때 $\sin\theta=t$의 해 $a,\ \pi-a$와 $\cos\theta=t$의 해 $b,\ 2\pi-b$를 $\theta$축에 표시하고, $t<0$일 때 $\cos\theta=t$의 해 $\pi-b',\ \pi+b'$와 $\sin\theta=t$의 해 $\pi+a',\ 2\pi-a'$를 표시]

ㄱ. $-1\le t<0$일 때,
$\sin a'=-t,\ \cos b'=-t$ $\left(0<a'\le\dfrac{\pi}{2},\ 0\le b'<\dfrac{\pi}{2}\right)$인 $a'$, $b'$을 잡으면
$\sin a'=-t=\cos b'$이므로 $a'+b'=\dfrac{\pi}{2}$이다.
$\sin\theta=t<0$의 해는 $\theta=\pi+a',\ 2\pi-a'$이고
$\cos\theta=t<0$의 해는 $\theta=\pi-b',\ \pi+b'$이다.
이 중 가장 작은 값은 $\pi-b'$, 가장 큰 값은 $2\pi-a'$이므로
$\alpha(t)+\beta(t)=\dfrac{2}{\pi}\{(\pi-b')+(2\pi-a')\}$
$\qquad\qquad\ =\dfrac{2}{\pi}\left(3\pi-\dfrac{\pi}{2}\right)=5$
(참)

ㄴ. $t=0$일 때, $\sin\theta=0$의 해는 $0,\ \pi$, $\cos\theta=0$의 해는 $\dfrac{\pi}{2},\ \dfrac{3\pi}{2}$이므로
$\alpha(0)=0,\ \beta(0)=3$, 즉 $\beta(0)-\alpha(0)=3$이다.
$\beta(t)-\alpha(t)=3$을 만족시키는 $t$를 $t$의 부호에 따라 나누어 찾자.
(i) $0<t\le1$일 때,
  $\sin a=t,\ \cos b=t$ $\left(0<a\le\dfrac{\pi}{2},\ 0\le b<\dfrac{\pi}{2}\right)$라 하면 $a+b=\dfrac{\pi}{2}$이다.
  $\sin\theta=t$의 해는 $a,\ \pi-a$, $\cos\theta=t$의 해는 $b,\ 2\pi-b$이므로
  가장 작은 값은 $a$와 $b$ 중 작은 값, 가장 큰 값은 $2\pi-b$이다.
  ⓐ $0<t\le\dfrac{\sqrt2}{2}$이면 $a\le\dfrac{\pi}{4}\le b$이므로
  $\beta(t)-\alpha(t)=\dfrac{2}{\pi}(2\pi-b-a)=\dfrac{2}{\pi}\left(2\pi-\dfrac{\pi}{2}\right)=3$
  ⓑ $\dfrac{\sqrt2}{2}<t\le1$이면 $b<\dfrac{\pi}{4}$이므로
  $\beta(t)-\alpha(t)=\dfrac{2}{\pi}(2\pi-2b)>\dfrac{2}{\pi}\left(2\pi-\dfrac{\pi}{2}\right)=3$
  따라서 $0<t\le1$에서 조건을 만족시키는 $t$의 범위는 $0<t\le\dfrac{\sqrt2}{2}$이다.
(ii) $-1\le t<0$일 때,
  ㄱ의 풀이에서
  $\beta(t)-\alpha(t)=\dfrac{2}{\pi}\{(2\pi-a')-(\pi-b')\}=\dfrac{2}{\pi}(\pi-a'+b')$
  이고 $a'>0$, $b'<\dfrac{\pi}{2}$이므로
  $\beta(t)-\alpha(t)<\dfrac{2}{\pi}\left(\pi+\dfrac{\pi}{2}\right)=3$
  즉, 조건을 만족시키지 않는다.
(i), (ii)에서
$\{t\mid\beta(t)-\alpha(t)=\beta(0)-\alpha(0)\}=\left\{t\,\middle|\,0\le t\le\dfrac{\sqrt2}{2}\right\}$
(참)

ㄷ. $\alpha(t)$가 어떤 값을 갖는지 살펴보자.
$-1\le t<0$이면 $\alpha(t)=\dfrac{2}{\pi}(\pi-b')$이고 $0\le b'<\dfrac{\pi}{2}$이므로 $1<\alpha(t)\le2$이다.
또 $t$가 $-1$에서 $0$으로 커지면 $-t=\cos b'$이 작아지므로 $b'$은 커지고 $\alpha(t)$는 감소한다.
$0\le t\le1$이면 $\alpha(t)=\dfrac{2}{\pi}\times(a\text{와 }b\text{ 중 작은 값})$이므로 $0\le\alpha(t)\le\dfrac12$이다.
따라서 $\alpha(t_1)=\alpha(t_2)$, $t_1<t_2$이려면 $t_1$, $t_2$가 모두 $0$ 이상이어야 하고,
$0\le t\le\dfrac{\sqrt2}{2}$에서 $\alpha(t)=\dfrac{2a}{\pi}$는 증가, $\dfrac{\sqrt2}{2}\le t\le1$에서 $\alpha(t)=\dfrac{2b}{\pi}$는 감소하므로
$0\le t_1<\dfrac{\sqrt2}{2}<t_2\le1$이고 $t_1$에 대한 $a$와 $t_2$에 대한 $b$가 같아야 한다.
이 공통의 값을 $c$라 하면
$t_1=\sin c,\ t_2=\cos c$
이므로
$t_1^2+t_2^2=1$ ⋯⋯ ㉠
한편 $t_2-t_1=\dfrac12$에서
$t_1^2+t_2^2-2t_1t_2=\dfrac14$ ⋯⋯ ㉡
㉠을 ㉡에 대입하면 $1-2t_1t_2=\dfrac14$이므로
$t_1\times t_2=\dfrac38$
이때 $t_1=\dfrac{-1+\sqrt7}{4}$, $t_2=\dfrac{1+\sqrt7}{4}$로 $0\le t_1<\dfrac{\sqrt2}{2}<t_2\le1$을 만족시키는 두 실수가 실제로 존재한다.
그런데 $\dfrac38\ne\dfrac13$이다.
(거짓)

이상에서 옳은 것은 ㄱ, ㄴ이다.

정답 ②
