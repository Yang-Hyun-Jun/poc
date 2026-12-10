20. 출제의도 : 함수의 연속성과 정적분의 성질을 이용하여 조건을 만족시키는 자연수를 구할 수 있는가?

정답풀이 :
$f(nx)=\pi\sin 2n\pi x$이고, 방정식 $f(nx)=0$의 실근은 $x=\dfrac{m}{2n}$ ($m$은 정수)이다.
$g(x)$의 함숫값은 $0$ 또는 $1$이므로, $f(nx)\neq 0$인 점에서 $g(x)$의 값이 바뀌면 $h(x)$는 그 점에서 불연속이다.
따라서 $h(x)$가 연속이려면 각 구간 $I_m=\left[\dfrac{m}{2n}, \dfrac{m+1}{2n}\right]$ 안에서 $g(x)$는 양 끝점을 제외하고 $0$ 또는 $1$로 일정해야 한다.
즉, 각 구간 $I_m$에서 $h(x)=f(nx)$이거나 $h(x)=0$이다.

각 구간에서의 정적분을 구하면
$$\int_{\frac{m}{2n}}^{\frac{m+1}{2n}}\pi\sin 2n\pi x\,dx=\left[-\frac{\cos 2n\pi x}{2n}\right]_{\frac{m}{2n}}^{\frac{m+1}{2n}}=\frac{\cos m\pi-\cos(m+1)\pi}{2n}=\frac{(-1)^m}{n}$$
이다.
구간 $[-1, 1]$은 $m=-2n, -2n+1, \cdots, 2n-1$인 $4n$개의 구간 $I_m$으로 나누어지고, 이 중 정적분이 $\dfrac{1}{n}$인 구간($m$이 짝수)은 $2n$개이다.
따라서 $\displaystyle\int_{-1}^{1}h(x)\,dx\le 2n\times\frac{1}{n}=2$이고, 등호가 성립하려면 $m$이 짝수인 모든 구간에서 $h(x)=f(nx)$, $m$이 홀수인 모든 구간에서 $h(x)=0$이어야 한다.

이제 $\displaystyle\int_{-1}^{1}xh(x)\,dx$를 구하자.
$m$이 짝수일 때 구간 $I_m$의 중점을 $c_m=\dfrac{2m+1}{4n}$이라 하고 $x=c_m+s$로 치환하면
$\sin 2n\pi(c_m+s)=\sin\left(m\pi+\dfrac{\pi}{2}+2n\pi s\right)=\cos 2n\pi s$ ($m$은 짝수)
이므로
$$\int_{I_m}xf(nx)\,dx=\int_{-\frac{1}{4n}}^{\frac{1}{4n}}(c_m+s)\pi\cos 2n\pi s\,ds$$
이다.
$s\cos 2n\pi s$는 기함수이므로 그 정적분은 $0$이고
$$\int_{I_m}xf(nx)\,dx=c_m\int_{I_m}f(nx)\,dx=\frac{2m+1}{4n}\times\frac{1}{n}$$
이다.
$m=2j$ ($j=-n, -n+1, \cdots, n-1$)라 하면
$$\int_{-1}^{1}xh(x)\,dx=\sum_{j=-n}^{n-1}\frac{4j+1}{4n^2}=\frac{4\times(-n)+2n}{4n^2}=-\frac{1}{2n}$$
($\displaystyle\sum_{j=-n}^{n-1}j=-n$)
$-\dfrac{1}{2n}=-\dfrac{1}{32}$에서
$n=16$

정답 ⑤
