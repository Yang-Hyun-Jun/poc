13. 출제의도 : 정적분의 성질과 절댓값을 포함한 함수의 정적분을 이용하여 명제의 참, 거짓을 판단할 수 있는가?

정답풀이 :
$f(0)=0$이고 최고차항의 계수가 6이므로 $f(x)=6x^2+bx$로 놓을 수 있다.
$$\int_0^2 f(x)\,dx=\left[2x^3+\frac{b}{2}x^2\right]_0^2=16+2b=4$$
에서 $b=-6$이므로
$f(x)=6x^2-6x=6x(x-1)$
이다.

ㄱ. $0\le x\le 1$에서 $f(x)\le 0$이고 $1\le x\le 2$에서 $f(x)\ge 0$이므로
$$\begin{aligned}\int_0^2|f(x)|\,dx&=-\int_0^1(6x^2-6x)\,dx+\int_1^2(6x^2-6x)\,dx\\&=-\Big[2x^3-3x^2\Big]_0^1+\Big[2x^3-3x^2\Big]_1^2\\&=1+\{4-(-1)\}=6\end{aligned}$$
(참)

ㄴ. $g(1)=0$인 일차함수 $g(x)$는 $g(x)=m(x-1)$ $(m\ne 0)$으로 놓을 수 있다.
$$\int_0^2 m(x-1)\,dx=m\left[\frac{1}{2}x^2-x\right]_0^2=m(2-2)=0$$
이므로
$$\int_0^2\{f(x)+g(x)\}\,dx=4+0=4$$
(참)

ㄷ. $\displaystyle\int_0^2\{f(x)+h(x)\}\,dx=4$이려면 $\displaystyle\int_0^2 h(x)\,dx=0$이어야 한다.
$h(x)=px+q$라 하면 $\displaystyle\int_0^2 h(x)\,dx=2p+2q=0$이므로 $q=-p$, 즉 $h(x)=p(x-1)$ $(p\ne 0)$이다.
이때
$$f(x)+h(x)=6x^2+(p-6)x-p=(x-1)(6x+p)$$
이다.
$$I(p)=\int_0^2|(x-1)(6x+p)|\,dx$$
라 하고, $k>6$인 모든 실수 $k$에 대하여 $I(p)=k$인 $p\ne 0$이 존재하는지 살펴보자.
$p>0$일 때, $0\le x\le 2$에서 $6x+p>0$이므로
$$\begin{aligned}I(p)&=\int_0^1(1-x)(6x+p)\,dx+\int_1^2(x-1)(6x+p)\,dx\\&=\left(1+\frac{p}{2}\right)+\left(5+\frac{p}{2}\right)\\&=6+p\end{aligned}$$
이다.
따라서 $k>6$인 각각의 실수 $k$에 대하여 $p=k-6>0$, 즉 $h(x)=(k-6)(x-1)$로 잡으면
$$\int_0^2\{f(x)+h(x)\}\,dx=4,\quad\int_0^2|f(x)+h(x)|\,dx=k$$
를 동시에 만족시킨다.
(참)

이상에서 옳은 것은 ㄱ, ㄴ, ㄷ이다.

정답 ⑤
