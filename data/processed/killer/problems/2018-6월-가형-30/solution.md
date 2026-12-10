30. 출제의도 : 정적분으로 정의된 함수의 그래프의 개형과 우함수, 기함수의 성질을 이용하여 조건을 만족시키는 값을 구할 수 있는가?

정답풀이 :
$f(-x)=f(x)$이므로 $f(x)$는 우함수이다.
$x\ge0$에서 $\ln(x^4+1)$은 증가하고 $c>0$이므로 $f(x)=0$을 만족시키는 양수 $x$는 하나뿐이다. 이 값을 $\beta$라 하면
$\ln(\beta^4+1)=c$, 즉 $\beta^4=e^c-1$ ⋯⋯ ㉠
이고, $|x|<\beta$에서 $f(x)<0$, $|x|>\beta$에서 $f(x)>0$이다.

$F(x)=\int_0^x f(t)\,dt$라 하면 $f(x)$가 우함수이므로 $F(x)$는 기함수이고
$g(x)=F(x)-F(a)$
이다. $F'(x)=f(x)$이므로 $F(x)$는 $x=-\beta$에서 극대, $x=\beta$에서 극소이고, $F(\beta)<F(0)=0$이다.
$M=F(-\beta)=-F(\beta)>0$이라 하자.
또 $x\to\infty$일 때 $f(x)\to\infty$이므로 $F(x)\to\infty$, $x\to-\infty$일 때 $F(x)\to-\infty$이다.

[그림: 함수 $y=F(x)$의 그래프. 원점에 대하여 대칭이고 $x=-\beta$에서 극댓값 $M$, $x=\beta$에서 극솟값 $-M$을 갖는다. 직선 $y=M$이 그래프와 $x=-\beta$에서 접하고 $x=\gamma$ $(\gamma>\beta)$에서 만나며, 직선 $y=-M$이 $x=-\gamma$에서 만나고 $x=\beta$에서 접한다.]

$g(a)=0$이므로 $y=g(x)$의 그래프는 항상 점 $(a,0)$을 지난다.
$y=g(x)$의 그래프가 $x$축과 만나는 점이 2개이려면 직선 $y=F(a)$가 곡선 $y=F(x)$와 서로 다른 두 점에서 만나야 하므로, 직선 $y=F(a)$가 극대점 또는 극소점에서 접해야 한다.
즉, $F(a)=M$ 또는 $F(a)=-M$이어야 한다.
$F(\gamma)=M$ $(\gamma>\beta)$인 $\gamma$를 잡으면 $F(x)$가 기함수이므로 $F(-\gamma)=-M$이고
$F(a)=M$에서 $a=-\beta$ 또는 $a=\gamma$
$F(a)=-M$에서 $a=-\gamma$ 또는 $a=\beta$
이다. 따라서 $m=4$이고 $\alpha_1=-\gamma$, $\alpha_4=\gamma$이다.

$a=\alpha_1=-\gamma$일 때
$g(x)=F(x)-F(-\gamma)=F(x)+M$
이고 $g(x)$는 $x=\beta$에서 극소이다.
조건 (가)에서 $\beta=1$이므로 ㉠에서 $e^c-1=1$, 즉 $e^c=2$이다.

조건 (나)의 양변을 각각 구해 보자.
$F(x)$가 기함수이므로 $\int_{-\gamma}^{\gamma}F(x)\,dx=0$이고
$\int_{\alpha_1}^{\alpha_m}g(x)\,dx=\int_{-\gamma}^{\gamma}\{F(x)+M\}\,dx=2\gamma M$
한편, $0\le x\le1$에서 $f(x)\le0$이므로
$\int_0^1|f(x)|\,dx=-\int_0^1 f(x)\,dx=-F(1)=M$
따라서 조건 (나)에서
$2\gamma M=k\gamma M$
$\gamma>0$, $M>0$이므로 $k=2$이다.
따라서
$mk\times e^c=4\times2\times2=16$

정답 16
