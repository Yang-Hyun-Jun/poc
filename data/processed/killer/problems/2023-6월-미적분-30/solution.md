30. 출제의도 : 함수의 그래프의 증가와 감소, 오목과 볼록을 이용하여 곡선과 접선의 교점의 개수를 조사할 수 있는가?

정답풀이 :
$f(x)=(x^2-ax)e^{-x}$에서
$f'(x)=-(x^2-(a+2)x+a)e^{-x}$
$f''(x)=\{x^2-(a+4)x+2a+2\}e^{-x}$
$P(x)=x^2-(a+2)x+a$라 하면 $f'(x)=-P(x)e^{-x}$이고, $x^2-(a+4)x+2a+2=P(x)-P'(x)$이다.
$P(0)=a>0$, $P(a)=-a<0$이므로 방정식 $P(x)=0$의 두 실근을 $\alpha$, $\beta$ $(\alpha<\beta)$라 하면
$0<\alpha<a<\beta$, $\alpha+\beta=a+2$
이때 $P'(\alpha)<0$, $P'(\beta)>0$이므로
$f''(\alpha)$의 부호는 $-P'(\alpha)>0$에서 양수, $f''(\beta)$의 부호는 $-P'(\beta)<0$에서 음수이다.
따라서 $f''(x)=0$의 두 실근을 $\gamma$, $\delta$ $(\gamma<\delta)$라 하면
$\alpha<\gamma<\beta<\delta$
이고, 함수 $f(x)$의 증가, 감소와 오목, 볼록은 다음과 같다.
$x<\alpha$에서 감소, $\alpha<x<\beta$에서 증가, $x>\beta$에서 감소
$x<\gamma$, $x>\delta$에서 아래로 볼록, $\gamma<x<\delta$에서 위로 볼록
또 $\lim_{x\to-\infty}f(x)=\infty$, $\lim_{x\to-\infty}f'(x)=-\infty$, $\lim_{x\to\infty}f(x)=0$, $\lim_{x\to\infty}f'(x)=0$이고, $x>a$에서 $f(x)>0$이다.
[그림: $y=f(x)$의 그래프. 원점과 $(a,0)$을 지나고, $x=\alpha$ $(0<\alpha<a)$에서 극솟값(음수), $x=\beta$ $(\beta>a)$에서 극댓값(양수)을 가지며 $x\to\infty$일 때 $x$축에 한없이 가까워진다. 변곡점의 $x$좌표 $\gamma$는 $\alpha$와 $\beta$ 사이, $\delta$는 $\beta$보다 크다.]
그러므로 $f'(x)$는 $x<\gamma$에서 증가, $\gamma<x<\delta$에서 감소, $x>\delta$에서 증가한다.

실수 $t$에 대하여 $m=f'(t)$, $\varphi(x)=f(x)-\{m(x-t)+f(t)\}$라 하면
$g(t)$는 방정식 $\varphi(x)=0$의 서로 다른 실근의 개수이고
$\varphi(t)=0$, $\varphi'(x)=f'(x)-m$, $\varphi'(t)=0$이다.
$\varphi'(x)$의 부호는 $f'(x)$와 $m$의 대소로 정해지므로 위의 $f'(x)$의 증가, 감소를 이용하여 $t$의 값의 범위에 따라 $g(t)$를 구하자.

(i) $t\le\alpha$일 때,
$x<\gamma$에서 $f'(x)$가 증가하므로 $x<t$에서 $\varphi'(x)<0$, $t<x<\gamma$에서 $\varphi'(x)>0$이고, $x<\gamma$, $x\ne t$에서 $\varphi(x)>0$이다.
특히 $t<\alpha$이면 $\varphi(\alpha)>0$, 즉 $f(\alpha)>m(\alpha-t)+f(t)$이고, $m<0$이므로 $x\ge\alpha$에서
$m(x-t)+f(t)\le m(\alpha-t)+f(t)<f(\alpha)\le f(x)$
$t=\alpha$이면 직선 $y=f(\alpha)$이고 $x\ne\alpha$에서 $f(x)>f(\alpha)$이다.
따라서 $g(t)=1$이다.

(ii) $\alpha<t<\gamma$일 때, $m>0$이다.
$x<t$에서는 (i)과 같이 $\varphi(x)>0$이다.
$x>t$에서 $\varphi'(x)$는 $t<x<\gamma$에서 양수, $\gamma<x<\delta$에서 감소, $x>\delta$에서 $\varphi'(x)<-m<0$이므로 $\varphi'(x)$의 부호는 한 번만 양에서 음으로 바뀐다.
또 $\lim_{x\to\infty}\varphi(x)=-\infty$이므로 $x>t$에서 $\varphi(x)=0$의 실근은 하나이다.
따라서 $g(t)=2$이다.

(iii) $t=\gamma$일 때,
$f'(x)$는 $x=\gamma$에서 최대이므로 $\varphi'(x)\le0$이고 $\varphi(x)$는 감소한다.
따라서 $g(\gamma)=1$이다.

(iv) $\gamma<t\le\beta$일 때, $m\ge0$이다.
$x<\gamma$에서 $f'(x)$는 $-\infty$에서 $f'(\gamma)>m$까지 증가하고, $\gamma<x<t$에서 $f'(x)>m$이므로 $\varphi(x)$는 감소하다가 증가하여 $\varphi(t)=0$에 이른다.
$\lim_{x\to-\infty}\varphi(x)=\infty$이므로 $x<t$에서 $\varphi(x)=0$의 실근은 하나이다.
$x>t$에서는 $f'(x)<m$이므로 $\varphi(x)<0$이다. ($t=\beta$이면 $x>\beta$에서 $f(x)<f(\beta)$이다.)
따라서 $g(t)=2$이다.

(v) $\beta<t<\delta$일 때, $m<0$이다.
$x<t$에서는 (iv)와 같은 이유로 실근이 하나이다.
$x>t$에서 $\varphi'(x)$는 $t<x\le\delta$에서 음수이고, $x>\delta$에서 $f'(x)$가 $f'(\delta)<m$에서 $0$으로 증가하므로 한 번 양수로 바뀐다.
$\lim_{x\to\infty}\varphi(x)=\infty$이므로 $x>t$에서 실근이 하나이다.
따라서 $g(t)=3$이다.

(vi) $t=\delta$일 때,
$f'(x)$는 $x>\gamma$에서 $x=\delta$일 때 최소이므로 $x>\gamma$에서 $\varphi'(x)\ge0$이고, $x>\delta$에서 $\varphi(x)>0$이다.
$x<\delta$에서는 (iv)와 같은 이유로 실근이 하나이므로 $g(\delta)=2$이다.

(vii) $t>\delta$일 때, $m<0$이다.
$x>t$에서 $\varphi'(x)>0$이므로 $\varphi(x)>0$이다.
$x<t$에서 $\varphi'(x)$의 부호는 $x<\gamma$에서 음에서 양으로, $\gamma<x<\delta$에서 양에서 음으로 바뀌고, $\delta<x<t$에서 음수이다.
이때 $t>\beta>a$이므로 $f(t)>0$이고
$\varphi(\alpha)=f(\alpha)-\{m(\alpha-t)+f(t)\}<0$ ($f(\alpha)<0$, $m(\alpha-t)>0$)
$\lim_{x\to-\infty}\varphi(x)=\infty$이고, $\varphi(x)$는 $t$의 왼쪽 가까이에서 양수이므로 $x<t$에서 $\varphi(x)=0$의 실근은 두 개이다.
따라서 $g(t)=3$이다.

이상에서
$g(t)=\begin{cases} 1 & (t\le\alpha) \\ 2 & (\alpha<t<\gamma) \\ 1 & (t=\gamma) \\ 2 & (\gamma<t<\beta) \\ 2 & (t=\beta) \\ 3 & (\beta<t<\delta) \\ 2 & (t=\delta) \\ 3 & (t>\delta) \end{cases}$
$\lim_{t\to5}g(t)$가 존재하고 $g(5)+\lim_{t\to5}g(t)=5$이려면
$g(5)=2$, $\lim_{t\to5}g(t)=3$
이어야 하므로 $5=\delta$이다.
즉, $5$는 방정식 $x^2-(a+4)x+2a+2=0$의 근이므로
$25-5a-20+2a+2=0$, $a=\frac{7}{3}$
이때 두 근은 $\frac{4}{3}$, $5$이므로 $\delta=5$가 맞다.

$\lim_{t\to k-}g(t)\ne\lim_{t\to k+}g(t)$를 만족시키는 $k$는
$\lim_{t\to\alpha-}g(t)=1$, $\lim_{t\to\alpha+}g(t)=2$
$\lim_{t\to\beta-}g(t)=2$, $\lim_{t\to\beta+}g(t)=3$
이므로 $\alpha$, $\beta$이고, $t=\gamma$, $t=\delta$에서는 좌극한과 우극한이 같다.
따라서 모든 $k$의 값의 합은
$\alpha+\beta=a+2=\frac{13}{3}$
이므로 $p=3$, $q=13$이고
$p+q=16$

정답 16
