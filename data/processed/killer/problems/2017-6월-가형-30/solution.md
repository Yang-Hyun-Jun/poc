30. 출제의도 : 우함수의 성질과 정적분으로 정의된 등식을 이용하여 삼각함수로 표현된 함수의 계수를 구할 수 있는가?

정답풀이 :
먼저 $a$의 값을 구하자.
조건 (나)에서 $x$ 대신 $-x-a$를 대입하면 $\int_{-x-a}^{-x}f(t)\,dt=\sin\left(-x-a+\frac\pi3\right)$이다.
좌변에서 $t=-s$로 놓고 조건 (가)를 이용하면 $\int_{-x-a}^{-x}f(t)\,dt=\int_{x}^{x+a}f(-s)\,ds=\int_x^{x+a}f(s)\,ds=\sin\left(x+\frac\pi3\right)$이다.
따라서 모든 실수 $x$에 대하여 $\sin\left(\frac\pi3-a-x\right)=\sin\left(\frac\pi3+x\right)$이다.
$\sin\left(\frac\pi3-a-x\right)-\sin\left(\frac\pi3+x\right)=2\cos\left(\frac\pi3-\frac a2\right)\sin\left(-\frac a2-x\right)=0$이 모든 $x$에서 성립하므로 $\cos\left(\frac\pi3-\frac a2\right)=0$이다.
$0<\frac a2<\pi$이므로 $\frac\pi3-\frac a2=-\frac\pi2$에서 $a=\frac{5\pi}{3}$이다.

이제 $f(x)=b\cos3x+c\cos5x$ ($0\le x\le\frac a2=\frac{5\pi}{6}$)에서 $b$, $c$를 구하는 두 식을 얻자.
(1) 조건 (나)에서 $x=-\frac a2$를 대입하면 $\int_{-\frac a2}^{\frac a2}f(t)\,dt=\sin\left(-\frac{5\pi}{6}+\frac\pi3\right)=-1$이다.
$f$가 우함수이므로 $\int_0^{\frac{5\pi}{6}}f(t)\,dt=-\frac12$이다.
$\int_0^{\frac{5\pi}{6}}(b\cos3t+c\cos5t)\,dt=\frac b3\sin\frac{5\pi}{2}+\frac c5\sin\frac{25\pi}{6}=\frac b3+\frac{c}{10}$
따라서 $\frac b3+\frac c{10}=-\frac12$, 즉 $10b+3c=-15$ ⋯⋯ ㉠
(2) 조건 (나)의 양변을 $x$에 대하여 미분하면 $f(x+a)-f(x)=\cos\left(x+\frac\pi3\right)$이다.
$x=-\frac a2+h$를 대입하면 $f\left(\frac a2+h\right)-f\left(-\frac a2+h\right)=\cos\left(h-\frac\pi2\right)=\sin h$이고, $f$가 우함수이므로 $f\left(\frac a2+h\right)-f\left(\frac a2-h\right)=\sin h$이다.
양변을 $h$에 대하여 미분하면 $f'\left(\frac a2+h\right)+f'\left(\frac a2-h\right)=\cos h$이다.
$h=0$을 대입하면 $2f'\left(\frac a2\right)=1$에서 $f'\left(\frac{5\pi}{6}\right)=\frac12$이다.
$f'(x)=-3b\sin3x-5c\sin5x$이므로 $f'\left(\frac{5\pi}{6}\right)=-3b-\frac52c=\frac12$, 즉 $6b+5c=-1$ ⋯⋯ ㉡
㉠, ㉡을 연립하면 $b=-\frac94$, $c=\frac52$이다.
(㉠×5−㉡×3을 하면 $32b=-72$이므로 $b=-\frac94$이고, 이를 ㉡에 대입하면 $c=\frac52$이다.)

$abc=\frac{5\pi}{3}\times\left(-\frac94\right)\times\frac52=-\frac{75}{8}\pi$
$p$와 $q$는 서로소인 자연수이므로 $p=8$, $q=75$이다.
따라서 $p+q=83$

정답 83
