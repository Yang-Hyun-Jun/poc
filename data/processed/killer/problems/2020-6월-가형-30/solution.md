30. 출제의도 : 삼각함수의 그래프의 대칭성과 치환적분법을 이용하여 정적분의 합을 구할 수 있는가?

정답풀이 :
$f\left(\frac{\pi}{4}\right)=3\sqrt2$에서
$$a\times\frac{\sqrt2}{4}+b\times\frac{\sqrt2}{2}=3\sqrt2,\quad a+2b=12$$
$f\left(\frac{\pi}{3}\right)=5\sqrt3$에서
$$a\times\frac{3\sqrt3}{8}+b\times\frac{\sqrt3}{2}=5\sqrt3,\quad 3a+4b=40$$
두 식을 연립하면 $a=16$, $b=-2$이므로
$$f(x)=16\sin^3x-2\sin x$$
$$f'(x)=(48\sin^2x-2)\cos x$$

먼저 $1<t<14$일 때 $x_n$이 어떻게 놓이는지 살펴보자.
$\sin x=s$ $(-1\le s\le1)$라 하고 $h(s)=16s^3-2s$라 하면 $h'(s)=48s^2-2$이므로 함수 $h(s)$는 $s=-\frac{1}{2\sqrt6}$에서 극대, $s=\frac{1}{2\sqrt6}$에서 극소이다.
극댓값은 $h\left(-\frac{1}{2\sqrt6}\right)=\frac{2}{3\sqrt6}<1$이고, $h(1)=14$이다.
따라서 $1<t<14$이면 $h(s)=t$를 만족시키는 $s$는 $\frac{1}{2\sqrt6}<s<1$에서 하나뿐이다.
즉, $\sin x=s$ $(0<s<1)$를 만족시키는 양수 $x$를 찾으면 되고, 이를 만족시키는 $0<x<\frac{\pi}{2}$인 $x$를 $\alpha$라 하면
$$x_1=\alpha,\ x_2=\pi-\alpha,\ x_3=2\pi+\alpha,\ x_4=3\pi-\alpha,\ \cdots$$
즉, 자연수 $k$에 대하여
$$x_{2k-1}=2(k-1)\pi+\alpha,\quad x_{2k}=(2k-1)\pi-\alpha$$

[그림: $y=f(x)$의 그래프와 직선 $y=t$ $(1<t<14)$. 직선이 $x>0$에서 각 봉우리의 왼쪽 비탈($x_1, x_3, \cdots$)과 오른쪽 비탈($x_2, x_4, \cdots$)에서 만나고, 두 교점은 직선 $x=\frac{\pi}{2}+2(k-1)\pi$에 대하여 대칭이다.]

이제 $f'(x_n)$의 값을 비교하자.
$\sin x_{2k-1}=\sin x_{2k}=\sin\alpha$이고, $\cos x_{2k-1}=\cos\alpha$, $\cos x_{2k}=-\cos\alpha$이므로
$$f'(x_{2k-1})=f'(x_1),\quad f'(x_{2k})=-f'(x_1)$$
따라서 $c_{2k-1}=c_1$, $c_{2k}=-c_1$이므로
$$\sum_{n=1}^{101}c_n=51c_1-50c_1=c_1$$

$c_1$을 구하기 위해 $0<x<\frac{\pi}{2}$에서 $t=f(x)$로 치환하자.
$1<t<14$인 각 $t$에 대하여 $x_1$은 $f(x_1)=t$ $\left(0<x_1<\frac{\pi}{2}\right)$를 만족시키는 수이므로 $t=f(x)$로 놓으면 $x_1=x$이고, $dt=f'(x)\,dx$이다.
또 $t=3\sqrt2$일 때 $x=\frac{\pi}{4}$, $t=5\sqrt3$일 때 $x=\frac{\pi}{3}$이다.
이때 $\frac{\pi}{4}\le x\le\frac{\pi}{3}$에서 $48\sin^2x-2>0$, $\cos x>0$이므로 $f'(x)\ne0$이다.
따라서 치환적분법에 의하여
$$\begin{aligned}
c_1&=\int_{\frac{\pi}{4}}^{\frac{\pi}{3}}\frac{f(x)}{f'(x)}\times f'(x)\,dx\\
&=\int_{\frac{\pi}{4}}^{\frac{\pi}{3}}(16\sin^3x-2\sin x)\,dx\\
&=\int_{\frac{\pi}{4}}^{\frac{\pi}{3}}\{16(1-\cos^2x)-2\}\sin x\,dx
\end{aligned}$$
$\cos x=u$로 놓으면 $-\sin x\,dx=du$이므로
$$\begin{aligned}
c_1&=\int_{\frac{1}{2}}^{\frac{\sqrt2}{2}}(14-16u^2)\,du\\
&=\left[14u-\frac{16}{3}u^3\right]_{\frac{1}{2}}^{\frac{\sqrt2}{2}}\\
&=\left(7\sqrt2-\frac{4\sqrt2}{3}\right)-\left(7-\frac{2}{3}\right)\\
&=-\frac{19}{3}+\frac{17}{3}\sqrt2
\end{aligned}$$

따라서 $p=-\frac{19}{3}$, $q=\frac{17}{3}$이므로
$$q-p=\frac{17}{3}+\frac{19}{3}=12$$

정답 12
