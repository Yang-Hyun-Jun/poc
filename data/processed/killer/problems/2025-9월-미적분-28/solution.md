28. 출제의도 : 역함수의 정적분과 부분적분법을 이용하여 정적분의 값을 구할 수 있는가?

정답풀이 :
$$I=\int_0^1 f'(2x)\sin\pi x\,dx$$
라 하자.
$g(0)=f'(0)\sin0+0=0$, $g(1)=f'(2)\sin\pi+1=1$이다.
함수 $g(x)$는 연속이고 역함수를 가지며 $g(0)<g(1)$이므로 $g(x)$는 증가하는 함수이다.
따라서 $\displaystyle\int_0^1 g^{-1}(x)\,dx$는 곡선 $y=g(x)$와 $y$축 및 직선 $y=1$로 둘러싸인 부분의 넓이이고, 한 변의 길이가 $1$인 정사각형의 넓이에서 $\displaystyle\int_0^1 g(x)\,dx$를 뺀 값과 같다.

[그림: 정사각형 $0\le x\le1$, $0\le y\le1$ 안에서 원점과 점 $(1,1)$을 잇는 증가하는 곡선 $y=g(x)$. 곡선 아래 부분이 $\int_0^1g(x)dx$, 곡선 위쪽 부분이 $\int_0^1g^{-1}(x)dx$이다.]

즉,
$$\int_0^1 g^{-1}(x)\,dx=1-\int_0^1 g(x)\,dx=1-\left(I+\frac12\right)=\frac12-I$$
이다.
주어진 등식에서
$$\frac12-I=2I+\frac14$$
이므로 $I=\dfrac{1}{12}$이다.

이제 구하는 정적분을 $I$로 나타내자.
$x=2t$로 놓으면 $dx=2\,dt$이므로 치환적분법에 의하여
$$\int_0^2 f(x)\cos\frac{\pi}{2}x\,dx=2\int_0^1 f(2t)\cos\pi t\,dt$$
이다.
부분적분법에 의하여
$$\int_0^1 f(2t)\cos\pi t\,dt=\left[f(2t)\times\frac{\sin\pi t}{\pi}\right]_0^1-\int_0^1 2f'(2t)\times\frac{\sin\pi t}{\pi}\,dt$$
$$=0-\frac{2}{\pi}I=-\frac{1}{6\pi}$$
이다.
따라서
$$\int_0^2 f(x)\cos\frac{\pi}{2}x\,dx=2\times\left(-\frac{1}{6\pi}\right)=-\frac{1}{3\pi}$$

정답 ③
