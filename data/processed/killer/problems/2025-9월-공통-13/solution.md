13. 출제의도 : 정적분과 넓이의 관계를 이용하여 넓이에 대한 조건을 만족시키는 상수를 구할 수 있는가?

정답풀이 :
$x<0$일 때 $f(-x)=-x^2+2x+6=f(x)$ $(x>0)$의 꼴이므로 모든 실수 $x$에 대하여 $f(-x)=f(x)$이다.
즉, 곡선 $y=f(x)$는 $y$축에 대하여 대칭이다.
$x\ge 0$일 때 $-x^2+2x+6=0$에서 $x^2-2x-6=0$이므로 $x=1+\sqrt{7}$이다.
따라서 $\mathrm{Q}(1+\sqrt{7},\ 0)$, $\mathrm{P}(-1-\sqrt{7},\ 0)$이다.
$q=1+\sqrt{7}$이라 하자.
$k>4>q$이므로 $q<x\le k$에서 $f(x)<0$이다.

넓이를 정적분으로 나타내면 곡선의 대칭성에 의하여
$A=2\displaystyle\int_0^{q} f(x)\,dx$
$B=-\displaystyle\int_q^{k} f(x)\,dx$
이다.
$A=2B$에서
$2\displaystyle\int_0^{q} f(x)\,dx=-2\int_q^{k} f(x)\,dx$
$\displaystyle\int_0^{q} f(x)\,dx+\int_q^{k} f(x)\,dx=0$
즉,
$\displaystyle\int_0^{k} (-x^2+2x+6)\,dx=0$
이어야 한다.
$\displaystyle\int_0^{k} (-x^2+2x+6)\,dx=-\frac{k^3}{3}+k^2+6k=-\frac{k}{3}(k^2-3k-18)=-\frac{k}{3}(k-6)(k+3)$
$k>4$이므로 $k=6$이다.
$k=6$은 $k>4$를 만족시킨다.

정답 ④
