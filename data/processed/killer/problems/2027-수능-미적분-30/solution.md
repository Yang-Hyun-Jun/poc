30. 출제의도 : 미분가능성과 삼각함수의 대칭성을 이용하여 함수를 결정하고 치환적분법으로 정적분의 값을 구할 수 있는가?

정답풀이 :
$$\varphi(x)=\sin x\left(\sqrt{1+3\cos^2x}-1\right)$$
이라 하면 조건 (가)에서 $|f(x)|=|\varphi(x)|$이다.
$\varphi(x)=0$인 $x$는 $\sin x=0$ 또는 $\cos x=0$인 $x$이다.

함수 $f(x)$가 미분가능하려면 $\varphi(x)$와 $-\varphi(x)$가 어디에서 바뀔 수 있는지 살펴보자.
$x=n\pi$ ($n$은 정수)일 때 $\sqrt{1+3\cos^2x}-1=1$이므로 $\varphi'(n\pi)=\cos n\pi\times1\ne0$이다.
이때 $f(x)$가 $x=n\pi$의 한쪽에서 $\varphi(x)$, 다른 쪽에서 $-\varphi(x)$이면 좌미분계수와 우미분계수의 부호가 달라 미분가능하지 않다.
즉, $x=n\pi$의 양쪽에서 $f(x)$는 모두 $\varphi(x)$이거나 모두 $-\varphi(x)$이어야 한다.
한편, $x=\dfrac{\pi}{2}+n\pi$에서는 $\varphi(x)=0$이고
$$\varphi'(x)=\cos x\left(\sqrt{1+3\cos^2x}-1\right)-\frac{3\sin^2x\cos x}{\sqrt{1+3\cos^2x}}=0$$
이므로 이 점에서는 $\varphi(x)$와 $-\varphi(x)$가 바뀌어도 미분가능하다.
따라서 세 구간
$$\left[0,\frac{\pi}{2}\right],\quad\left[\frac{\pi}{2},\frac{3\pi}{2}\right],\quad\left[\frac{3\pi}{2},2\pi\right]$$
에서 각각 $f(x)=\varepsilon_1\varphi(x)$, $\varepsilon_2\varphi(x)$, $\varepsilon_3\varphi(x)$ ($\varepsilon_i$는 $1$ 또는 $-1$)로 놓을 수 있다.

$\varphi(\pi-x)=\varphi(x)$, $\varphi(\pi+x)=-\varphi(x)$, $\varphi(-x)=-\varphi(x)$임을 이용하여 조건 (나)로 부호를 정하자.
$$A=\int_0^{\frac{\pi}{2}}\varphi(x)\,dx\ (A>0)$$
라 하면
$$\int_{\frac{\pi}{2}}^{\pi}\varphi(x)\,dx=A,\quad \int_{\pi}^{\frac{3\pi}{2}}\varphi(x)\,dx=-A,\quad \int_{\frac{3\pi}{2}}^{2\pi}\varphi(x)\,dx=-A$$
이므로
$$\int_0^{2\pi}f(x)\,dx=\varepsilon_1A+\varepsilon_2(A-A)-\varepsilon_3A=(\varepsilon_1-\varepsilon_3)A$$
이다.
이 값이 양수이려면 $\varepsilon_1=1$, $\varepsilon_3=-1$이어야 한다.
또 $x=\pi+u$로 놓으면
$$\int_{\frac{\pi}{2}}^{\frac{3\pi}{2}}x\varphi(x)\,dx=-\int_{-\frac{\pi}{2}}^{\frac{\pi}{2}}(\pi+u)\varphi(u)\,du=-\pi\int_{-\frac{\pi}{2}}^{\frac{\pi}{2}}\varphi(u)\,du-\int_{-\frac{\pi}{2}}^{\frac{\pi}{2}}u\varphi(u)\,du$$
이다.
$\varphi(u)$는 기함수이므로 첫째 적분은 $0$이고, $u\varphi(u)$는 우함수이며 $0<u<\dfrac{\pi}{2}$에서 $u\varphi(u)>0$이므로 둘째 적분은 양수이다.
즉, $\displaystyle\int_{\frac{\pi}{2}}^{\frac{3\pi}{2}}x\varphi(x)\,dx<0$이므로 $\displaystyle\int_{\frac{\pi}{2}}^{\frac{3\pi}{2}}xf(x)\,dx>0$이려면 $\varepsilon_2=-1$이어야 한다.

[그림: $0\le x\le2\pi$에서 $y=f(x)$의 그래프. $0\le x\le\frac{\pi}{2}$에서 $y=\varphi(x)\ge0$, $\frac{\pi}{2}\le x\le\frac{3\pi}{2}$에서 $y=-\varphi(x)$ ($\frac{\pi}{2}<x<\pi$에서 음수, $\pi<x<\frac{3\pi}{2}$에서 양수), $\frac{3\pi}{2}\le x\le2\pi$에서 $y=-\varphi(x)\ge0$. $x=\frac{\pi}{2}$, $\frac{3\pi}{2}$에서 $x$축에 접한다.]

이제 $\alpha$를 구하자.
$$B=\int_0^{\frac{\pi}{2}}\varphi(x)\cos x\,dx$$
라 하면 앞과 같은 대칭성에 의하여
$$\int_{\frac{\pi}{2}}^{\pi}\varphi(x)\cos x\,dx=-B,\quad\int_{\pi}^{\frac{3\pi}{2}}\varphi(x)\cos x\,dx=B,\quad\int_{\frac{3\pi}{2}}^{2\pi}\varphi(x)\cos x\,dx=-B$$
이다.
따라서
$$\int_0^{2\pi}f(x)\cos x\,dx=B-(-B+B)-(-B)=2B$$
$$\int_{\frac{\pi}{2}}^{\pi}f(x)\cos x\,dx=-(-B)=B$$
이므로 $\alpha=3B$이다.
$\cos x=s$로 놓으면 $-\sin x\,dx=ds$이므로 치환적분법에 의하여
$$B=\int_0^1 s\left(\sqrt{1+3s^2}-1\right)ds=\int_0^1 s\sqrt{1+3s^2}\,ds-\frac12$$
이다.
$1+3s^2=w$로 놓으면 $6s\,ds=dw$이므로
$$\int_0^1 s\sqrt{1+3s^2}\,ds=\frac16\int_1^4\sqrt w\,dw=\frac16\times\frac23\left(8-1\right)=\frac79$$
이다.
즉, $B=\dfrac79-\dfrac12=\dfrac{5}{18}$이고 $\alpha=\dfrac56$이다.
따라서
$$90\times\alpha=75$$

정답 75
