30. 출제의도 : 부분적분법과 삼각함수의 성질을 이용하여 정적분으로 정의된 함수의 극소를 조사할 수 있는가?

정답풀이 :
$y=f(x)$의 그래프는 점 $(t,\ 1)$을 꼭짓점으로 하고 구간 $[t-1,\ t+1]$에서만 $0$이 아닌 값을 갖는 삼각형 모양이다.
따라서 $g(t)$는 구간 $[t-1,\ t+1]$과 구간 $[k,\ k+8]$이 겹치는 정도에 따라 달라지므로, 다음과 같이 경우를 나누어 구하자.
이때 $k$가 홀수이므로 $\cos(k\pi)=-1$, $\cos\{(k+1)\pi\}=1$이다.

먼저 계산에 쓸 두 정적분을 구하자. $0\le c\le1$일 때 부분적분법에 의하여
$\displaystyle\int_0^c(c-u)\cos(\pi u)\,du=\left[\frac{(c-u)\sin(\pi u)}{\pi}\right]_0^c+\frac1\pi\int_0^c\sin(\pi u)\,du=\frac{1-\cos(\pi c)}{\pi^2}$ ⋯⋯ ㉠
또 $[t-1,\ t+1]$ 전체에서 적분하면 $x=t+u$로 치환하여
$\displaystyle\int_{t-1}^{t+1}f(x)\cos(\pi x)\,dx=\int_{-1}^{1}(1-|u|)\{\cos(\pi t)\cos(\pi u)-\sin(\pi t)\sin(\pi u)\}\,du$
이고, $(1-|u|)\sin(\pi u)$는 기함수, $(1-|u|)\cos(\pi u)$는 우함수이므로 ㉠에서 $c=1$인 경우를 이용하면
$\displaystyle\int_{t-1}^{t+1}f(x)\cos(\pi x)\,dx=2\cos(\pi t)\int_0^1(1-u)\cos(\pi u)\,du=\frac{4\cos(\pi t)}{\pi^2}$ ⋯⋯ ㉡

(i) $t\le k-1$ 또는 $t\ge k+9$일 때,
  $[k,\ k+8]$에서 $f(x)=0$이므로 $g(t)=0$이다.
(ii) $k+1\le t\le k+7$일 때,
  $[t-1,\ t+1]\subset[k,\ k+8]$이므로 ㉡에 의하여
  $g(t)=\dfrac{4\cos(\pi t)}{\pi^2}$
(iii) $k-1\le t\le k$일 때,
  $g(t)=\displaystyle\int_k^{t+1}f(x)\cos(\pi x)\,dx$이고, 적분 구간에서 $x\ge k\ge t$이므로 $f(x)=1-(x-t)$이다.
  $x=k+u$, $c=t+1-k$로 놓으면 $f(x)=c-u$, $\cos(\pi x)=-\cos(\pi u)$이므로 ㉠에 의하여
  $g(t)=-\displaystyle\int_0^c(c-u)\cos(\pi u)\,du=-\frac{1-\cos(\pi c)}{\pi^2}$
  이때 $\cos(\pi c)=\cos\{\pi(t-k)+\pi\}=\cos(\pi t)$이므로
  $g(t)=\dfrac{\cos(\pi t)-1}{\pi^2}$
(iv) $k\le t\le k+1$일 때,
  ㉡의 적분에서 $[t-1,\ k]$ 부분을 빼면 된다.
  $x\le k\le t$이므로 $f(x)=1-(t-x)$이고, $x=k-w$, $c=k+1-t$로 놓으면 $\cos(\pi x)=-\cos(\pi w)$, $f(x)=c-w$이므로 ㉠에 의하여
  $\displaystyle\int_{t-1}^{k}f(x)\cos(\pi x)\,dx=-\int_0^c(c-w)\cos(\pi w)\,dw=-\frac{1-\cos(\pi c)}{\pi^2}$
  이때 $\cos(\pi c)=\cos\{(k+1)\pi-\pi t\}=\cos(\pi t)$이므로
  $g(t)=\dfrac{4\cos(\pi t)}{\pi^2}+\dfrac{1-\cos(\pi t)}{\pi^2}=\dfrac{1+3\cos(\pi t)}{\pi^2}$
(v) $k+7\le t\le k+9$일 때,
  $x$ 대신 $2k+8-x$로 치환하면 $\cos\{\pi(2k+8-x)\}=\cos(\pi x)$이고 $f$의 그래프는 직선 $x=t$에 대하여 대칭이므로
  $g(2k+8-t)=g(t)$이다. 즉, 함수 $y=g(t)$의 그래프는 직선 $t=k+4$에 대하여 대칭이다.

이제 $g(t)$가 극소이고 $g(\alpha)<0$인 $\alpha$를 찾자.
(iii)에서 $t$가 $k-1$에서 $k$까지 증가할 때 $\cos(\pi t)$는 $1$에서 $-1$까지 감소하므로 $g(t)$는 $0$에서 $-\dfrac{2}{\pi^2}$까지 감소한다.
(iv)에서 $t$가 $k$에서 $k+1$까지 증가할 때 $\cos(\pi t)$는 $-1$에서 $1$까지 증가하므로 $g(t)$는 $-\dfrac{2}{\pi^2}$에서 $\dfrac{4}{\pi^2}$까지 증가한다.
따라서 $g(t)$는 $t=k$에서 극소이고 $g(k)=-\dfrac{2}{\pi^2}<0$이다.
(ii)에서 $g(t)$는 $\cos(\pi t)=-1$인 $t=k+2,\ k+4,\ k+6$에서 극소이고 극솟값은 $-\dfrac{4}{\pi^2}<0$이다.
(v)의 대칭성에 의하여 $g(t)$는 $t=k+8$에서 극소이고 $g(k+8)=-\dfrac{2}{\pi^2}$이다.
(i)에서 $g(t)=0$인 구간에서는 $g(t)<0$이 아니므로 조건을 만족시키는 $\alpha$가 아니다.

[그림: $y=g(t)$의 그래프. $t\le k-1$에서 $0$, $t=k$에서 $-\frac{2}{\pi^2}$로 내려갔다가 $t=k+1$에서 $\frac{4}{\pi^2}$, $t=k+2,\ k+4,\ k+6$에서 $-\frac{4}{\pi^2}$, $t=k+3,\ k+5,\ k+7$에서 $\frac{4}{\pi^2}$, $t=k+8$에서 $-\frac{2}{\pi^2}$, $t\ge k+9$에서 $0$. 직선 $t=k+4$에 대하여 대칭]

이상에서 $\alpha_1,\ \alpha_2,\ \cdots,\ \alpha_m$은 $k,\ k+2,\ k+4,\ k+6,\ k+8$이고 $m=5$이다.
$\displaystyle\sum_{i=1}^{5}\alpha_i=5k+20=45$
이므로 $k=5$이고, 이는 홀수이므로 조건을 만족시킨다.
또
$\displaystyle\sum_{i=1}^{5}g(\alpha_i)=2\times\left(-\frac{2}{\pi^2}\right)+3\times\left(-\frac{4}{\pi^2}\right)=-\frac{16}{\pi^2}$
따라서
$\displaystyle k-\pi^2\sum_{i=1}^{m}g(\alpha_i)=5+16=21$

정답 21
