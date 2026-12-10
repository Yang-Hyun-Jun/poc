21. 출제의도 : 정적분으로 정의된 함수의 도함수와 치환적분법을 이용하여 정적분의 값을 구할 수 있는가?

정답풀이 :
$\int_0^1 f(x)\,dx\ne\int_0^1|f(x)|\,dx$이므로 $f(x)<0$인 $x$가 닫힌구간 $[0,\ 1]$에 존재한다.
또 $\int_0^1 f(x)\,dx=2>0$이므로 $f(x)>0$인 $x$도 존재한다.
함수 $f(x)$는 증가하는 연속함수이므로 사잇값의 정리에 의하여 $f(c)=0$인 $c$ $(0<c<1)$가 하나 존재하고
$0\le x<c$에서 $f(x)<0$, $c<x\le1$에서 $f(x)>0$이다.

먼저 각 구간에서의 정적분의 값을 구하자.
$$\int_0^c f(x)\,dx+\int_c^1 f(x)\,dx=2$$
$$-\int_0^c f(x)\,dx+\int_c^1 f(x)\,dx=2\sqrt2$$
두 식을 연립하면
$$\int_0^c f(x)\,dx=1-\sqrt2,\quad \int_c^1 f(x)\,dx=1+\sqrt2$$
따라서
$$F(c)=\int_0^c|f(t)|\,dt=\sqrt2-1,\quad F(1)=\int_0^1|f(t)|\,dt=2\sqrt2$$

$F'(x)=|f(x)|$이므로 $f(x)F(x)$를 $F(x)F'(x)$로 나타내기 위해 구간을 나누자.
$0\le x\le c$에서 $F'(x)=-f(x)$이고, $c\le x\le1$에서 $F'(x)=f(x)$이다.
따라서
$$\begin{aligned}
\int_0^1 f(x)F(x)\,dx&=-\int_0^c F'(x)F(x)\,dx+\int_c^1 F'(x)F(x)\,dx\\
&=-\left[\frac{1}{2}\{F(x)\}^2\right]_0^c+\left[\frac{1}{2}\{F(x)\}^2\right]_c^1\\
&=\frac{1}{2}\{F(1)\}^2-\{F(c)\}^2+\frac{1}{2}\{F(0)\}^2
\end{aligned}$$
$F(0)=0$이므로
$$\begin{aligned}
\int_0^1 f(x)F(x)\,dx&=\frac{1}{2}\times8-(\sqrt2-1)^2\\
&=4-(3-2\sqrt2)\\
&=1+2\sqrt2
\end{aligned}$$

정답 ④
