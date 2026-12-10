21. 출제의도 : 구간에서의 최댓값과 최솟값으로 정의된 함수의 미분가능성을 이용하여 삼차함수를 구할 수 있는가?

정답풀이 :
구간 $(-\infty,\ t]$에서 $f(x)$의 최댓값을 $h_1(t)$, 구간 $[t,\ \infty)$에서 $f(x)$의 최솟값을 $h_2(t)$라 하면 $g(t)=h_1(t)h_2(t)$이다.
모든 실수 $x$에 대하여 $f'(x)\ge 0$이면 $f(x)$는 증가하므로 $h_1(t)=h_2(t)=f(t)$이고 $g(t)=\{f(t)\}^2$이다.
이때 $g(t)$는 실수 전체의 집합에서 미분가능하므로 조건 (가)에서 좌미분계수와 우미분계수의 차가 $36$이라는 조건을 만족시키지 않는다.
따라서 $f(x)$는 극댓값과 극솟값을 갖는다.

$f(x)$가 $x=\alpha$에서 극댓값 $M$, $x=\beta$에서 극솟값 $m$을 갖는다고 하자. $(\alpha<\beta)$
$f(\gamma)=m$, $\gamma<\alpha$인 실수 $\gamma$와 $f(\delta)=M$, $\delta>\beta$인 실수 $\delta$를 잡자.
[그림: 극대점 $(\alpha,\ M)$, 극소점 $(\beta,\ m)$을 갖는 삼차함수 $y=f(x)$의 그래프. 점선 $y=M$이 그래프와 $x=\alpha$에서 접하고 $x=\delta$에서 만나며, 점선 $y=m$이 그래프와 $x=\gamma$에서 만나고 $x=\beta$에서 접한다. $x$축 위에 $\gamma<\alpha<\beta<\delta$ 순서로 표시]
그래프에서 $h_1(t)$, $h_2(t)$를 구하면
$h_1(t)=\begin{cases} f(t) & (t\le\alpha) \\ M & (\alpha\le t\le\delta) \\ f(t) & (t\ge\delta)\end{cases}$, $\quad h_2(t)=\begin{cases} f(t) & (t\le\gamma) \\ m & (\gamma\le t\le\beta) \\ f(t) & (t\ge\beta)\end{cases}$
이므로
$g(t)=\begin{cases} \{f(t)\}^2 & (t\le\gamma) \\ mf(t) & (\gamma\le t\le\alpha) \\ Mm & (\alpha\le t\le\beta) \\ Mf(t) & (\beta\le t\le\delta) \\ \{f(t)\}^2 & (t\ge\delta)\end{cases}$
이다.

$g(t)$가 미분가능하지 않을 수 있는 $t=\gamma,\ \alpha,\ \beta,\ \delta$에서 미분가능성을 살펴보자.
$t=\alpha$에서 좌미분계수는 $mf'(\alpha)=0$, 우미분계수는 $0$이므로 미분가능하다.
같은 방법으로 $t=\beta$에서도 미분가능하다.
$t=\gamma$에서 (좌미분계수)$-$(우미분계수)$=2mf'(\gamma)-mf'(\gamma)=mf'(\gamma)$
$t=\delta$에서 (좌미분계수)$-$(우미분계수)$=Mf'(\delta)-2Mf'(\delta)=-Mf'(\delta)$
이때 $f'(\gamma)>0$, $f'(\delta)>0$이다.
따라서 조건 (가)를 만족시키려면
$a=\gamma>0,\ mf'(\gamma)=36$ 또는 $a=\delta>0,\ -Mf'(\delta)=36$ ⋯⋯ ㉠
이어야 한다.
즉, $m>0$이거나 $M<0$이어야 한다.

또한 $\alpha\le t\le\beta$에서 $g'(t)=0$이므로 조건 (나)의 $b$의 집합은 닫힌구간 $[\alpha,\ \beta]$를 포함한다.
그 밖의 $b$는 $t<\gamma$ 또는 $t>\delta$에서 $2f(t)f'(t)=0$, 즉 $f(t)=0$인 $t$이다. ($\gamma<t<\alpha$, $\beta<t<\delta$에서는 $m\ne 0$, $M\ne 0$이면 $g'(t)\ne 0$이다.)
$m>0$인 경우와 $M<0$인 경우로 나누어 살펴보자.

(i) $m>0$일 때,
  방정식 $f(x)=0$의 실근은 $\gamma$보다 작은 하나뿐이므로 조건 (나)에서 이 실근이 $-1$이고 $\beta=2$이다.
  $f(x)-m=(x-2)^2(x-\gamma)$로 놓을 수 있고, $f(-1)=0$에서
  $m=-(-3)^2(-1-\gamma)=9(1+\gamma)$
  $f'(x)=(x-2)(3x-2-2\gamma)$에서 $f'(\gamma)=(\gamma-2)^2$이다.
  ㉠에서 $a=\gamma>0$이고 $9(1+\gamma)(\gamma-2)^2=36$, 즉
  $(1+\gamma)(2-\gamma)^2=4$
  이어야 한다.
  그런데 $(1+\gamma)(2-\gamma)^2-4=\gamma^3-3\gamma^2=\gamma^2(\gamma-3)$이므로 $\gamma=0$ 또는 $\gamma=3$이다.
  $\gamma=0$은 $\gamma>0$에 모순이고, $\gamma=3$은 $\gamma<\alpha<\beta=2$에 모순이다.
  따라서 조건을 만족시키지 않는다.
(ii) $M<0$일 때,
  방정식 $f(x)=0$의 실근은 $\delta$보다 큰 하나뿐이므로 조건 (나)에서 $\alpha=-1$이고 이 실근이 $2$이다.
  $f(x)-M=(x+1)^2(x-\delta)$로 놓을 수 있고, $f(2)=0$에서
  $M=-9(2-\delta)$
  $f'(x)=(x+1)(3x+1-2\delta)$에서 $f'(\delta)=(\delta+1)^2$이다.
  ㉠에서 $a=\delta>0$이고 $9(2-\delta)(\delta+1)^2=36$, 즉
  $(2-\delta)(\delta+1)^2=4$
  이어야 한다.
  $(2-\delta)(\delta+1)^2-4=-\delta^3+3\delta-2=-(\delta-1)^2(\delta+2)$
  이므로 $\delta=1$ 또는 $\delta=-2$이고, $\delta>0$이므로 $\delta=1$이다.

(i), (ii)에서 $\delta=1$이고
$f(x)=(x+1)^2(x-1)-9$
이다.
이때 $f'(x)=(x+1)(3x-1)$이므로 $\alpha=-1$, $\beta=\dfrac{1}{3}$이고, $M=f(-1)=-9<0$, $\delta=1>\beta$이다.
$f(2)=9-9=0$이고 $2>\delta$이므로 $g'(b)=0$인 $b$는 $-1\le b\le\dfrac{1}{3}$ 또는 $b=2$이다.
또한 $t=1$에서 (좌미분계수)$-$(우미분계수)$=-Mf'(1)=9\times 4=36$이므로 조건 (가), (나)를 모두 만족시킨다.
따라서
$f(5)=6^2\times 4-9=135$

정답 135
